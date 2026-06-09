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

## Fase 10: Evolucao

- Adicionar dashboard.
- Simular Data Lake local.
- Adicionar particionamento.
- Adicionar monitoramento de qualidade.
- Adaptar arquitetura para Azure.
