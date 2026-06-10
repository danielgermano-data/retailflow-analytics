# RetailFlow Analytics

Pipeline de Engenharia de Dados para analise de vendas, pedidos e entregas em um cenario de varejo/e-commerce.

## Objetivo

O RetailFlow Analytics simula uma empresa de varejo que precisa organizar dados de clientes, produtos, pedidos, pagamentos e entregas para gerar indicadores confiaveis para o negocio.

O projeto foi criado para demonstrar, de forma pratica e incremental, competencias importantes para vagas de Engenharia de Dados Junior:

- Python para ingestao e validacao de dados.
- SQL para transformacao e consultas analiticas.
- PostgreSQL como banco relacional e Data Warehouse.
- Docker Compose para ambiente local reproduzivel.
- Camadas de dados `bronze`, `silver` e `gold`.
- Airflow para orquestracao de pipelines.
- dbt para transformacoes SQL e documentacao de modelos.
- Testes e validacoes de qualidade de dados.
- GitHub Actions para CI.
- Documentacao tecnica clara.

## Por Que Este Projeto Existe

O BankGuard mostra um fluxo bancario com PostgreSQL, FastAPI, ETL, Data Warehouse e qualidade de dados.

O RetailFlow Analytics complementa esse portfolio mostrando uma arquitetura mais proxima de pipelines modernos de dados, com camadas de processamento, orquestracao e transformacoes analiticas.

## Escopo Profissional

Este projeto sera construido como uma arquitetura completa de Engenharia de Dados local, inspirada em ambientes reais.

A ideia nao e usar ferramentas sem criterio. Cada tecnologia entra para representar uma responsabilidade comum em times de dados:

- **Docker Compose**: cria um ambiente reproduzivel.
- **PostgreSQL**: armazena dados relacionais e tabelas analiticas.
- **MinIO**: simula um Data Lake compativel com S3.
- **Python**: realiza ingestao, validacao e automacao.
- **Airflow**: orquestra o pipeline de ponta a ponta.
- **dbt**: organiza transformacoes SQL, testes e documentacao dos modelos.
- **Great Expectations**: valida qualidade de dados com regras explicitas.
- **DuckDB ou PySpark**: processa arquivos analiticos e simula processamento em escala.
- **Metabase ou Power BI**: consome a camada gold para visualizacao.
- **GitHub Actions**: executa validacoes automaticas no repositorio.

## Entregas Planejadas

O projeto sera dividido em entregas para manter uma evolucao clara:

### Versao 1: Pipeline Funcional

1. Gerar dados simulados de varejo.
2. Carregar dados brutos na camada `bronze`.
3. Validar e padronizar dados na camada `silver`.
4. Criar tabelas analiticas na camada `gold`.
5. Criar consultas SQL de negocio.

### Versao 2: Orquestracao e Transformacoes

1. Criar DAG no Airflow.
2. Separar tarefas de ingestao, validacao e transformacao.
3. Criar modelos dbt staging, intermediate e marts.
4. Adicionar testes dbt.
5. Gerar documentacao dbt.

### Versao 3: Data Lake e Qualidade

1. Adicionar MinIO como Data Lake local.
2. Armazenar arquivos brutos em formato CSV/JSON.
3. Gerar arquivos tratados em Parquet.
4. Adicionar validacoes com Great Expectations.
5. Registrar falhas de qualidade em tabelas de auditoria.

### Versao 4: Analytics e Entrega Profissional

1. Criar dashboards no Metabase ou Power BI.
2. Adicionar GitHub Actions.
3. Adicionar testes automatizados.
4. Finalizar README profissional.
5. Criar guia de entrevista e explicacao tecnica.

## Escopo do MVP

O MVP sera construido em etapas:

1. Gerar dados simulados de varejo.
2. Carregar dados brutos na camada `bronze`.
3. Validar e padronizar dados na camada `silver`.
4. Criar tabelas analiticas na camada `gold`.
5. Orquestrar o pipeline com Airflow.
6. Modelar transformacoes com dbt.
7. Criar consultas de negocio.
8. Adicionar testes, lint e CI.
9. Documentar a arquitetura e as decisoes tecnicas.

## Perguntas de Negocio

O projeto deve responder perguntas como:

- Qual foi a receita total por mes?
- Qual foi o ticket medio dos pedidos?
- Quais produtos venderam mais?
- Qual regiao gerou mais receita?
- Qual foi a taxa de cancelamento?
- Quais pedidos tiveram atraso na entrega?
- Quais clientes fizeram mais compras?

## Arquitetura Simplificada

```text
Arquivos CSV/JSON
-> Python ingestion
-> PostgreSQL bronze
-> dbt staging/silver
-> dbt marts/gold
-> Consultas SQL e dashboards
-> Airflow orquestrando o fluxo
```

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
|   `-- diagrams/
|-- sql/
|   |-- bronze/
|   |-- silver/
|   `-- gold/
|-- src/
|   `-- retailflow/
|       |-- ingestion/
|       |-- quality/
|       `-- utils/
`-- tests/
```

## Stack Planejada

- Python
- SQL
- PostgreSQL
- Docker Compose
- Apache Airflow
- dbt
- Pandas
- MinIO
- Great Expectations
- DuckDB ou PySpark
- Metabase ou Power BI
- Pytest
- Ruff
- GitHub Actions

## Documentacao

- [Arquitetura](docs/01-arquitetura.md)
- [Roadmap](docs/02-roadmap.md)
- [Modelagem inicial](docs/03-modelagem-inicial.md)
- [Stack e decisoes tecnicas](docs/04-stack-e-decisoes.md)
- [Guia de execucao local](docs/05-guia-execucao-local.md)

## Como Executar Localmente

### 1. Abrir o Docker Desktop

Antes de subir o banco, abra o Docker Desktop e espere ele ficar em execucao.

### 2. Subir PostgreSQL e MinIO

```bash
docker compose up -d
```

Servicos disponiveis:

- PostgreSQL: `localhost:5434`
- MinIO API: `http://localhost:9000`
- MinIO Console: `http://localhost:9001`

### 3. Criar ambiente Python

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

### 4. Executar o pipeline

```bash
python -m retailflow.run_pipeline
```

Esse comando:

- Gera dados simulados em `data/raw`.
- Cria schemas `bronze`, `silver`, `gold` e `audit`.
- Carrega dados brutos na camada `bronze`.
- Valida qualidade dos dados.
- Registra problemas em `audit.data_quality_issues`.
- Cria tabelas tratadas na camada `silver`.
- Cria dimensoes e fato na camada `gold`.

### 5. Rodar testes

```bash
pytest -q
```

### 6. Rodar lint

```bash
ruff check .
```

## Consultas Analiticas

As consultas principais ficam em `sql/gold`:

- `01_receita_mensal.sql`
- `02_produtos_mais_vendidos.sql`
- `03_clientes_recorrentes.sql`
- `04_qualidade_dados.sql`

## Status de Validacao

- Testes automatizados: OK.
- Lint com Ruff: OK.
- Instalação local do pacote: OK.
- Execucao completa com PostgreSQL: pendente de Docker Desktop em execucao no ambiente local.

## Como Explicar Em Entrevista

O RetailFlow Analytics e um projeto de Engenharia de Dados que simula um fluxo de dados de varejo. A ideia e receber dados brutos de pedidos, clientes, produtos, pagamentos e entregas, armazenar os arquivos em um Data Lake local, carregar os dados em uma camada bronze, aplicar regras de qualidade e padronizacao na camada silver, e gerar tabelas analiticas na camada gold para responder perguntas de negocio.

O projeto demonstra conceitos importantes como ingestao de dados, ETL/ELT, modelagem dimensional, qualidade de dados, SQL analitico, Data Lake, orquestracao com Airflow, transformacoes com dbt, validacao com Great Expectations, processamento analitico com DuckDB ou PySpark e organizacao profissional de repositorio.

## Status

Projeto em construcao.

Primeira etapa concluida:

- Estrutura inicial criada.
- Escopo do MVP definido.
- Documentacao inicial adicionada.

## Licenca

Este projeto sera distribuido sob a licenca MIT.
