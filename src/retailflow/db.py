from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from retailflow.config import get_database_url


def create_db_engine() -> Engine:
    return create_engine(get_database_url(), future=True)


def run_sql_file(engine: Engine, path: Path) -> None:
    sql = path.read_text(encoding="utf-8")
    statements = [statement.strip() for statement in sql.split(";") if statement.strip()]

    with engine.begin() as conn:
        for statement in statements:
            conn.execute(text(statement))


def replace_table(engine: Engine, df: pd.DataFrame, schema: str, table: str) -> None:
    df.to_sql(table, engine, schema=schema, if_exists="replace", index=False)
