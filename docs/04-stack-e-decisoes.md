# Stack e Decisoes Tecnicas

Este documento explica por que cada ferramenta existe no RetailFlow Analytics.

O objetivo e evitar uma arquitetura artificial. Cada tecnologia representa uma responsabilidade real em projetos de Engenharia de Dados.

## Python

Python sera usado para ingestao, automacao, validacoes iniciais e geracao de dados simulados.

Resposta em entrevista:

> Usei Python porque e uma linguagem muito comum em Engenharia de Dados, principalmente para criar pipelines, automatizar cargas, tratar arquivos e integrar diferentes sistemas.

## PostgreSQL

PostgreSQL sera usado como banco relacional e tambem como Data Warehouse local.

Resposta em entrevista:

> Usei PostgreSQL porque queria demonstrar modelagem relacional, SQL, constraints, indices e consultas analiticas. Para um projeto local, ele simula bem uma base operacional e uma camada analitica.

## Docker Compose

Docker Compose sera usado para subir os servicos do projeto de forma reproduzivel.

Resposta em entrevista:

> Usei Docker Compose para que o projeto pudesse ser executado em qualquer maquina com menos configuracao manual. Isso tambem aproxima o projeto de ambientes reais, onde servicos sao isolados.

## Airflow

Airflow sera usado para orquestrar as etapas do pipeline.

Resposta em entrevista:

> Usei Airflow porque pipelines de dados precisam de ordem, dependencias, logs e reprocessamento. Ele deixa claro o fluxo entre ingestao, validacao, transformacao e carga analitica.

## dbt

dbt sera usado para transformacoes SQL, testes e documentacao dos modelos.

Resposta em entrevista:

> Usei dbt para separar transformacoes analiticas da ingestao. Ele ajuda a organizar modelos, aplicar testes, documentar tabelas e criar uma camada confiavel para analytics.

## MinIO

MinIO sera usado para simular um Data Lake local compativel com S3.

Resposta em entrevista:

> Usei MinIO para simular um Data Lake sem depender de uma conta cloud. A ideia e mostrar como dados brutos e tratados podem ser armazenados fora do banco, em uma arquitetura parecida com ambientes cloud.

## Great Expectations

Great Expectations sera usado para regras de qualidade de dados.

Resposta em entrevista:

> Usei Great Expectations para deixar as validacoes explicitas e documentadas. Em projetos reais, nao basta carregar dados; e preciso garantir qualidade, consistencia e rastreabilidade.

## DuckDB ou PySpark

O projeto podera usar DuckDB para processamento local de arquivos Parquet ou PySpark para simular processamento distribuido.

Resposta em entrevista:

> Avaliei DuckDB e PySpark porque ambos aparecem em contextos de processamento analitico. DuckDB e excelente para processamento local e leve. PySpark e mais indicado quando o volume cresce e existe necessidade de processamento distribuido.

## Metabase ou Power BI

Uma ferramenta de BI sera usada para visualizar indicadores finais.

Resposta em entrevista:

> Inclui uma camada de visualizacao porque Engenharia de Dados deve gerar valor para o negocio. A camada gold precisa ser consumivel por analistas, gestores ou ferramentas de BI.

## GitHub Actions

GitHub Actions sera usado para CI.

Resposta em entrevista:

> Usei GitHub Actions para mostrar boas praticas de engenharia: testes, lint e validacoes automaticas antes de considerar o projeto pronto.

## Por Que Nao Usar Tudo Desde o Primeiro Dia?

Porque projetos profissionais evoluem por etapas. Primeiro o pipeline precisa funcionar. Depois entram orquestracao, qualidade, Data Lake, processamento analitico, dashboard e CI.

Essa abordagem mostra maturidade tecnica: cada ferramenta entra quando existe uma necessidade clara.
