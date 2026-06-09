# Roadmap do Projeto

## Fase 1: Fundacao

- Criar estrutura de pastas.
- Definir objetivo do projeto.
- Definir stack tecnica.
- Criar README inicial.
- Criar documentacao de arquitetura.

## Fase 2: Dados Simulados

- Criar datasets de clientes, produtos, pedidos, pagamentos e entregas.
- Documentar o dicionario de dados.
- Salvar arquivos na pasta `data/raw`.

## Fase 3: Banco PostgreSQL

- Criar Docker Compose.
- Criar schemas `bronze`, `silver` e `gold`.
- Criar tabelas de entrada.
- Criar indices e constraints quando fizer sentido.

## Fase 4: Ingestao Com Python

- Ler arquivos CSV/JSON.
- Validar colunas obrigatorias.
- Carregar dados na camada `bronze`.
- Registrar erros de carga.

## Fase 5: Qualidade de Dados

- Validar valores nulos.
- Validar pedidos sem cliente.
- Validar pagamentos negativos.
- Validar datas inconsistentes.
- Validar status invalidos.

## Fase 6: Transformacoes Com dbt

- Criar modelos staging.
- Criar modelos silver.
- Criar tabelas gold.
- Adicionar testes dbt.
- Gerar documentacao dbt.

## Fase 7: Orquestracao Com Airflow

- Criar DAG principal.
- Orquestrar ingestao.
- Orquestrar transformacoes dbt.
- Adicionar logs e dependencias.

## Fase 8: Analytics

- Criar consultas SQL de negocio.
- Criar metricas de vendas.
- Criar metricas de entrega.
- Criar metricas de cancelamento.

## Fase 9: Qualidade Profissional

- Adicionar testes com Pytest.
- Adicionar lint com Ruff.
- Adicionar GitHub Actions.
- Revisar README.
- Preparar explicacao para entrevistas.

## Fase 10: Data Lake Local

- Adicionar MinIO ao Docker Compose.
- Criar buckets para `raw`, `trusted` e `analytics`.
- Salvar dados brutos no bucket `raw`.
- Salvar dados tratados em Parquet no bucket `trusted`.
- Documentar a diferenca entre banco relacional e Data Lake.

## Fase 11: Great Expectations

- Criar suite de validacao para clientes.
- Criar suite de validacao para pedidos.
- Criar suite de validacao para pagamentos.
- Validar nulos, duplicidades, status invalidos e datas inconsistentes.
- Salvar relatorios de qualidade.

## Fase 12: Processamento Analitico

- Avaliar DuckDB para processamento local de arquivos Parquet.
- Avaliar PySpark para simular processamento distribuido.
- Criar comparativo tecnico entre DuckDB e PySpark.
- Usar uma das opcoes no pipeline final.

## Fase 13: Dashboard

- Criar dashboard no Metabase ou Power BI.
- Mostrar receita total.
- Mostrar ticket medio.
- Mostrar pedidos por mes.
- Mostrar taxa de cancelamento.
- Mostrar atraso medio de entrega.

## Fase 14: CI e Entrega Profissional

- Criar GitHub Actions.
- Rodar testes automatizados.
- Rodar lint.
- Validar estrutura do projeto.
- Revisar README final.
- Criar guia de entrevista.

## Fase 15: Evolucao Cloud

- Documentar como adaptar o projeto para Azure.
- Mapear MinIO para Azure Data Lake Storage.
- Mapear Airflow para Azure Data Factory.
- Mapear PostgreSQL local para Azure Database for PostgreSQL ou Synapse.
- Mapear dbt para dbt Cloud ou execucao em pipeline.
- Mapear dashboard para Power BI.
