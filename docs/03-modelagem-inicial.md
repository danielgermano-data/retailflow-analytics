# Modelagem Inicial

## Entidades Operacionais

O projeto vai simular as seguintes entidades:

- clientes
- produtos
- pedidos
- itens_pedido
- pagamentos
- entregas

## Modelo Analitico Planejado

### Tabelas Fato

- `gold.fato_pedidos`
- `gold.fato_entregas`

### Dimensoes

- `gold.dim_cliente`
- `gold.dim_produto`
- `gold.dim_tempo`
- `gold.dim_regiao`

## Justificativa

A tabela `fato_pedidos` concentra os eventos de compra e permite analisar receita, quantidade de pedidos, ticket medio e cancelamentos.

A tabela `fato_entregas` permite analisar atrasos, tempo medio de entrega e desempenho logistico.

As dimensoes organizam os atributos usados para filtros e agrupamentos, como cliente, produto, tempo e regiao.
