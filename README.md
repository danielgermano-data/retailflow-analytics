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
- Pytest
- Ruff
- GitHub Actions

## Como Explicar Em Entrevista

O RetailFlow Analytics e um projeto de Engenharia de Dados que simula um fluxo de dados de varejo. A ideia e receber dados brutos de pedidos, clientes, produtos, pagamentos e entregas, carregar esses dados em uma camada bronze, aplicar regras de qualidade e padronizacao na camada silver, e gerar tabelas analiticas na camada gold para responder perguntas de negocio.

O projeto demonstra conceitos importantes como ingestao de dados, ETL/ELT, modelagem dimensional, qualidade de dados, SQL analitico, orquestracao com Airflow, transformacoes com dbt e organizacao profissional de repositorio.

## Status

Projeto em construcao.

Primeira etapa concluida:

- Estrutura inicial criada.
- Escopo do MVP definido.
- Documentacao inicial adicionada.

## Licenca

Este projeto sera distribuido sob a licenca MIT.
