# Apresentacao do Projeto

## Nome

RetailFlow Analytics

## Descricao Curta

Pipeline de Engenharia de Dados para varejo/e-commerce com Python, PostgreSQL, Docker, qualidade de dados, modelagem dimensional e consultas analiticas.

## Descricao Para GitHub

Projeto de Engenharia de Dados que simula um pipeline de varejo, realizando ingestao de dados CSV, carga em PostgreSQL, organizacao em camadas bronze/silver/gold, validacoes de qualidade, auditoria de erros, modelagem dimensional e consultas SQL analiticas. O repositorio tambem inclui Docker Compose, testes com Pytest, lint com Ruff, estrutura inicial de Airflow, dbt e GitHub Actions.

## Texto Para LinkedIn

Estou desenvolvendo o **RetailFlow Analytics**, um projeto de Engenharia de Dados focado em simular um pipeline de dados para varejo/e-commerce.

Neste projeto, trabalhei com:

- Python para ingestao e automacao.
- PostgreSQL para armazenamento e Data Warehouse local.
- Docker Compose para ambiente reproduzivel.
- Camadas bronze, silver e gold.
- Validacoes de qualidade de dados.
- Auditoria de registros inconsistentes.
- Modelagem dimensional com tabelas fato e dimensao.
- Consultas SQL analiticas.
- Testes automatizados com Pytest.
- Lint com Ruff.
- Estrutura inicial para Airflow, dbt, MinIO e CI.

O objetivo do projeto e demonstrar um fluxo de dados de ponta a ponta: desde arquivos brutos ate tabelas analiticas prontas para responder perguntas de negocio.

Esse projeto complementa meus estudos e portfolio em Engenharia de Dados, fortalecendo conhecimentos em pipelines, SQL, modelagem, qualidade de dados e boas praticas de desenvolvimento.

## Pitch De 30 Segundos

O RetailFlow Analytics e um projeto de Engenharia de Dados que simula um pipeline de varejo. Eu gerei dados de clientes, produtos, pedidos, pagamentos e entregas, carreguei esses dados em PostgreSQL e organizei o fluxo em camadas bronze, silver e gold. Tambem implementei validacoes de qualidade, auditoria de erros, modelagem dimensional e consultas SQL para responder perguntas de negocio.

## Pitch De 1 Minuto

O RetailFlow Analytics simula um ambiente de dados de uma empresa de varejo/e-commerce. O pipeline recebe arquivos CSV com dados de clientes, produtos, pedidos, pagamentos e entregas. Esses dados sao carregados na camada bronze, tratados e validados na camada silver, e depois organizados na camada gold em um modelo analitico com dimensoes e fato.

Durante o desenvolvimento, apliquei conceitos de Engenharia de Dados como ETL/ELT, qualidade de dados, auditoria, modelagem dimensional, SQL analitico, testes automatizados, Docker, Git e documentacao tecnica. Tambem deixei o projeto preparado para evoluir com Airflow, dbt, MinIO e dashboard em BI.

## Principais Decisoes Tecnicas

- Usei PostgreSQL para simular banco operacional e Data Warehouse local.
- Usei Python porque e uma linguagem comum para ingestao, validacao e automacao de pipelines.
- Separei o pipeline em bronze, silver e gold para melhorar organizacao, rastreabilidade e confiabilidade.
- Registrei falhas de qualidade em uma tabela de auditoria para simular controle de dados em ambiente real.
- Criei consultas SQL para mostrar que o pipeline gera valor para o negocio.
- Adicionei testes e lint para demonstrar boas praticas de engenharia.

## Perguntas Que Podem Surgir Em Entrevista

### Por que separar bronze, silver e gold?

Porque cada camada tem uma responsabilidade. Bronze preserva dados brutos, silver aplica limpeza e regras de qualidade, e gold entrega dados prontos para analise.

### Por que usar PostgreSQL?

Porque ele permite demonstrar SQL, modelagem, constraints, indices e consultas analiticas em um ambiente local e reproduzivel.

### Por que registrar problemas de qualidade?

Porque em projetos reais nem todo dado invalido deve simplesmente desaparecer. Registrar falhas permite auditoria, correcao e rastreabilidade.

### Por que incluir Airflow e dbt?

Porque Airflow representa orquestracao de pipelines e dbt representa transformacoes SQL documentadas e testaveis. Mesmo que o MVP ainda seja executado por Python, a estrutura ja mostra como o projeto pode evoluir profissionalmente.

## Descricao Para Curriculo

RetailFlow Analytics - Pipeline de Engenharia de Dados para varejo/e-commerce. Desenvolvi pipeline em Python para gerar, validar e carregar dados em PostgreSQL, estruturando camadas bronze, silver e gold. Implementei regras de qualidade, auditoria de inconsistencias, modelagem dimensional, consultas SQL analiticas, testes automatizados, lint, Docker Compose e estrutura inicial para Airflow, dbt e GitHub Actions.
