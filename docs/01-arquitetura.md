# Arquitetura do RetailFlow Analytics

## Visao Geral

O RetailFlow Analytics segue uma arquitetura em camadas para simular um pipeline de dados moderno.

As camadas sao:

- `bronze`: dados brutos recebidos das fontes.
- `silver`: dados limpos, padronizados e validados.
- `gold`: dados prontos para analise e indicadores de negocio.

Essa separacao facilita rastreabilidade, qualidade, manutencao e auditoria dos dados.

## Fluxo de Dados

```text
Fontes de dados
  CSV/JSON
      |
      v
Python ingestion
      |
      v
PostgreSQL - bronze
      |
      v
dbt - staging/silver
      |
      v
dbt - marts/gold
      |
      v
SQL analytics / dashboard
```

## Componentes

### Python

Responsavel por ler arquivos de entrada, fazer validacoes iniciais e carregar os dados brutos no PostgreSQL.

### PostgreSQL

Usado como banco principal do projeto. Ele armazena as camadas bronze, silver e gold em schemas separados.

### dbt

Responsavel por transformacoes SQL, documentacao dos modelos e testes de dados.

### Airflow

Responsavel por orquestrar o pipeline, controlando a ordem de execucao das etapas.

### GitHub Actions

Responsavel por executar verificacoes automaticas, como testes e lint, a cada push no repositorio.

## Decisoes Tecnicas

### Por que usar camadas bronze, silver e gold?

Porque esse padrao separa dados brutos, dados tratados e dados analiticos. Isso melhora a organizacao e torna o pipeline mais facil de explicar, testar e evoluir.

### Por que usar dbt?

Porque dbt e muito usado em projetos analiticos para transformar dados com SQL, criar documentacao e aplicar testes nos modelos.

### Por que usar Airflow?

Porque Airflow demonstra orquestracao real de pipelines, um conhecimento muito valorizado em vagas de Engenharia de Dados.

### Por que usar PostgreSQL?

Porque e um banco relacional robusto, gratuito, muito usado em estudos e suficiente para simular um Data Warehouse local.
