"""Carga de vendas entregues da Olist e reconciliação das tabelas Gold no PostgreSQL."""

from contextlib import contextmanager, redirect_stdout
from decimal import Decimal
import hashlib
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
import uuid
from zipfile import ZipFile

import pandas as pd
import psycopg
from psycopg import sql
from sqlalchemy import URL

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from retailflow import run_pipeline as etl

SHA = "967e41e04fc306fe604e2a693f488995a8b41e5047418f8a5c8e4abd6deca784"


@contextmanager
def banco_temporario():
    """Cria um banco exclusivo para esta execução e remove apenas esse banco."""
    admin = os.environ["POSTGRES_ADMIN_DSN"]
    nome = "validacao_" + uuid.uuid4().hex
    with psycopg.connect(admin, autocommit=True) as conn:
        conn.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(nome)))
        try:
            yield psycopg.conninfo.make_conninfo(admin, dbname=nome)
        finally:
            conn.execute(
                sql.SQL("DROP DATABASE {} WITH (FORCE)").format(sql.Identifier(nome))
            )


def executar(arquivo):
    if hashlib.sha256(arquivo.read_bytes()).hexdigest() != SHA:
        raise ValueError("Verifique a versão do arquivo Olist.")
    with ZipFile(arquivo) as z:

        def ler(nome):
            return pd.read_csv(z.open("olist_" + nome + "_dataset.csv"), dtype=str)

        orders = ler("orders")
        o = orders[
            (orders.order_purchase_timestamp >= "2018-01-01")
            & (orders.order_purchase_timestamp < "2018-01-08")
            & orders.order_status.eq("delivered")
        ].copy()

        def filtrar(nome):
            df = ler(nome)
            return df[df.order_id.isin(o.order_id)].copy()

        itens = filtrar("order_items")
        pagamentos = filtrar("order_payments")
        cad = ler("customers")
        prod = ler("products")
    mercadoria = sum(map(Decimal, itens.price))
    pago = sum(map(Decimal, pagamentos.payment_value))
    assert set(itens.order_id) == set(pagamentos.order_id) == set(o.order_id)
    p = (
        pagamentos.assign(valor=pagamentos.payment_value.map(Decimal))
        .groupby("order_id")
        .agg(
            payment_amount=("valor", "sum"),
            payment_method=("payment_type", lambda s: "+".join(sorted(set(s)))),
        )
    )
    p["payment_status"] = (
        "approved"  # Convenção da avaliação para pedidos entregues e aprovados.
    )
    assert o.order_approved_at.notna().all()
    c = cad[cad.customer_id.isin(o.customer_id)].copy()
    # Colunas exigidas pelo esquema. A fonte anonimiza o cliente e omite nome e e-mail.
    c["customer_name"] = "Cliente anonimizado"
    c["email"] = "indisponivel@example.invalid"
    c["region"] = None
    c["created_at"] = None
    c = c.rename(columns={"customer_state": "state"})
    pr = prod[prod.product_id.isin(itens.product_id)].copy()
    pr["product_name"] = pr.product_id
    pr["category"] = pr.product_category_name
    pr["unit_price"] = pr.product_id.map(
        itens.sort_values(["order_id", "order_item_id"])
        .groupby("product_id")
        .price.first()
    )
    vendas = (
        o[["order_id", "customer_id", "order_purchase_timestamp", "order_status"]]
        .rename(
            columns={"order_purchase_timestamp": "order_date", "order_status": "status"}
        )
        .merge(
            p.payment_amount.rename("total_amount"),
            on="order_id",
            validate="one_to_one",
        )
    )
    entrega = o[
        ["order_id", "order_delivered_customer_date", "order_estimated_delivery_date"]
    ].rename(
        columns={
            "order_delivered_customer_date": "delivered_at",
            "order_estimated_delivery_date": "promised_delivery_date",
        }
    )
    linhas = (
        itens[["order_id", "product_id", "order_item_id", "price"]]
        .rename(columns={"price": "unit_price"})
        .assign(quantity=1)
    )
    tabelas = dict(
        customers=c[
            ["customer_id", "customer_name", "email", "state", "region", "created_at"]
        ],
        products=pr[["product_id", "product_name", "category", "unit_price"]],
        orders=vendas,
        order_items=linhas,
        payments=p.reset_index(),
        deliveries=entrega,
    )
    with TemporaryDirectory() as tmp, banco_temporario() as dsn:
        for nome, df in tabelas.items():
            df.to_csv(Path(tmp) / (nome + ".csv"), index=False)
        dados = psycopg.conninfo.conninfo_to_dict(dsn)
        uri = URL.create(
            "postgresql+psycopg",
            username=dados.get("user"),
            password=dados.get("password"),
            host=dados.get("host"),
            port=int(dados.get("port", 5432)),
            database=dados["dbname"],
        )
        with (
            patch.object(etl, "DATA_RAW_DIR", Path(tmp)),
            patch.dict(
                os.environ, {"DATABASE_URL": uri.render_as_string(hide_password=False)}
            ),
        ):
            with redirect_stdout(sys.stderr):
                etl.run()
        with psycopg.connect(dsn) as conn:
            pedidos, bruto = conn.execute(
                "SELECT count(*), sum(round(total_amount::numeric,2)) FROM gold.fact_orders"
            ).fetchone()
            total_itens, valor = conn.execute(
                "SELECT count(*), sum(round(line_amount::numeric,2)) FROM gold.fact_order_items"
            ).fetchone()
            falhas = conn.execute(
                "SELECT count(*) FROM audit.data_quality_issues"
            ).fetchone()[0]
            assert (
                pedidos == len(o)
                and total_itens == len(itens)
                and bruto == pago
                and valor == mercadoria
                and falhas == 0
            )
    return dict(
        sha256=SHA,
        pedidos_entregues=pedidos,
        itens=total_itens,
        parcelas_ou_metodos=len(pagamentos),
        pagamentos_brl=str(bruto),
        mercadorias_brl=str(valor),
        ocorrencias_de_qualidade=falhas,
    )


if __name__ == "__main__":
    print(json.dumps(executar(Path(sys.argv[1])), indent=2))
