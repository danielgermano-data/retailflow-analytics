# RetailFlow Analytics

Pipeline de Engenharia de Dados para varejo/e-commerce com Python, PostgreSQL, Docker, camadas Bronze/Silver/Gold, qualidade de dados, SQL analitico, dbt, Airflow e CI.

## Visao Geral

O **RetailFlow Analytics** simula uma empresa de varejo que precisa transformar dados operacionais de clientes, produtos, pedidos, pagamentos e entregas em informacoes confiaveis para analise de negocio.

O projeto foi desenvolvido como portfolio profissional de Engenharia de Dados, com foco em demonstrar:

- Ingestao de dados com Python.
- Organizacao em camadas `bronze`, `silver` e `gold`.
- Persistencia em PostgreSQL.
- Validacoes de qualidade de dados.
- Modelagem dimensional para analytics.
- Consultas SQL para perguntas de negocio.
- Orquestracao planejada com Airflow.
- Transformacoes analiticas planejadas com dbt.
- Ambiente local com Docker Compose.
- Testes automatizados, lint e GitHub Actions.
- Documentacao tecnica clara para GitHub e entrevistas.

## Problema Simulado

Uma empresa de varejo recebe dados de diferentes fontes:

- Clientes
- Produtos
- Pedidos
- Itens dos pedidos
- Pagamentos
- Entregas

Esses dados precisam ser carregados, validados, tratados e organizados para responder perguntas como:

- Qual foi a receita mensal?
- Quais produtos venderam mais?
- Quais clientes geraram mais receita?
- Quantos pedidos foram cancelados?
- Quais entregas tiveram atraso?
- Quais registros apresentaram problemas de qualidade?

## Arquitetura

```text
Arquivos CSV
    |
    v
Python ingestion
    |
    v
PostgreSQL - bronze
    |
    v
Validacoes de qualidade
    |
    v
PostgreSQL - silver
    |
    v
Modelagem dimensional
    |
    v
PostgreSQL - gold
    |
    v
Consultas SQL / BI / Analytics
```

## Camadas de Dados

### Bronze

Camada de dados brutos. Recebe os arquivos CSV como chegaram da fonte, preservando a estrutura original para rastreabilidade.

### Silver

Camada de dados tratados. Remove registros invalidos, padroniza tipos, aplica regras de consistencia e prepara os dados para consumo analitico.

### Gold

Camada analitica. Contem tabelas dimensionais e fatos para responder perguntas de negocio.

Tabelas principais:

- `gold.dim_customer`
- `gold.dim_product`
- `gold.dim_time`
- `gold.fact_orders`

## Stack Tecnica

| Categoria | Tecnologia |
| --- | --- |
| Linguagem | Python |
| Banco de dados | PostgreSQL |
| Transformacao e analytics | SQL, Pandas |
| Ambiente local | Docker Compose |
| Data Lake local | MinIO |
| Orquestracao | Airflow |
| Transformacoes analiticas | dbt |
| Qualidade de dados | Regras em Python, auditoria em banco |
| Testes | Pytest |
| Lint | Ruff |
| CI | GitHub Actions |
| Versionamento | Git e GitHub |

## Estrutura do Projeto

```text
retailflow-analytics/
|-- airflow/
|   `-- dags/
|-- data/
|   |-- raw/
|   `-- processed/
|-- dbt/
|   `-- models/
|       |-- staging/
|       `-- marts/
|-- docs/
|-- sql/
|   |-- bronze/
|   |-- silver/
|   `-- gold/
|-- src/
|   `-- retailflow/
|       |-- ingestion/
|       |-- quality/
|       `-- utils/
|-- tests/
|-- docker-compose.yml
|-- pyproject.toml
`-- README.md
```

## Como Executar Localmente

### 1. Subir os servicos

Abra o Docker Desktop e rode:

```bash
docker compose up -d
```

Servicos:

- PostgreSQL: `localhost:5434`
- MinIO API: `http://localhost:9000`
- MinIO Console: `http://localhost:9001`

### 2. Criar ambiente Python

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

### 3. Executar o pipeline

```bash
python -m retailflow.run_pipeline
```

Esse comando:

- Gera dados simulados em `data/raw`.
- Cria schemas `bronze`, `silver`, `gold` e `audit`.
- Carrega dados brutos na camada `bronze`.
- Executa validacoes de qualidade.
- Registra falhas em `audit.data_quality_issues`.
- Cria tabelas tratadas na camada `silver`.
- Cria tabelas dimensionais e fato na camada `gold`.
- Cria indices para consultas analiticas.

### 4. Rodar testes

```bash
pytest -q
```

### 5. Rodar lint

```bash
ruff check .
```

## Resultado Esperado

Ao executar o pipeline com sucesso:

```text
RetailFlow pipeline finished successfully.
Bronze tables loaded: 6
Data quality issues found: 4
Gold tables loaded: 4
```

## Consultas Analiticas

As consultas ficam em `sql/gold`:

- `01_receita_mensal.sql`
- `02_produtos_mais_vendidos.sql`
- `03_clientes_recorrentes.sql`
- `04_qualidade_dados.sql`

Exemplos de analises:

- Receita total por mes.
- Produtos com maior receita.
- Clientes mais recorrentes.
- Ranking de clientes por faturamento.
- Ocorrencias de problemas de qualidade por regra.

## Qualidade de Dados

O projeto implementa validacoes para:

- Colunas obrigatorias.
- Valores nulos.
- Status invalidos de pedido.
- Status invalidos de pagamento.
- Valores negativos.
- Pedidos associados a clientes inexistentes.

As falhas encontradas sao registradas na tabela:

```text
audit.data_quality_issues
```

## Status de Validacao

Status local informado apos execucao:

- Docker Compose executado com sucesso.
- Pipeline Python executado com sucesso.
- PostgreSQL conectado.
- Camadas `bronze`, `silver`, `gold` e `audit` criadas.
- Dados simulados carregados.
- Regras de qualidade executadas.
- Tabelas analiticas criadas.
- Testes automatizados executados com sucesso.
- Lint com Ruff executado com sucesso.

Validacoes automatizadas:

```text
pytest -q
4 passed

ruff check .
All checks passed!
```

## Documentacao

- [Arquitetura](docs/01-arquitetura.md)
- [Roadmap](docs/02-roadmap.md)
- [Modelagem inicial](docs/03-modelagem-inicial.md)
- [Stack e decisoes tecnicas](docs/04-stack-e-decisoes.md)
- [Guia de execucao local](docs/05-guia-execucao-local.md)
- [Apresentacao do projeto](docs/06-apresentacao-projeto.md)

## Como Explicar Em Entrevista

O RetailFlow Analytics e um projeto de Engenharia de Dados que simula um pipeline de varejo. Eu criei dados de clientes, produtos, pedidos, pagamentos e entregas, carreguei esses dados em PostgreSQL, organizei o fluxo em camadas bronze, silver e gold, implementei regras de qualidade e gerei tabelas analiticas para responder perguntas de negocio.

O objetivo foi demonstrar um fluxo proximo de um ambiente real: ingestao, validacao, tratamento, modelagem dimensional, consultas SQL, testes, documentacao e versionamento. Tambem deixei a estrutura preparada para evoluir com Airflow, dbt, MinIO e ferramentas de BI.

## Roadmap

- Adicionar execucao completa da DAG no Airflow.
- Evoluir modelos dbt com testes e documentacao.
- Salvar arquivos tratados em formato Parquet.
- Integrar MinIO como Data Lake local.
- Adicionar Great Expectations.
- Criar dashboard no Metabase ou Power BI.
- Publicar o projeto no GitHub com CI ativo.

## Licenca

Este projeto esta licenciado sob a MIT License. Veja o arquivo [LICENSE](LICENSE).
