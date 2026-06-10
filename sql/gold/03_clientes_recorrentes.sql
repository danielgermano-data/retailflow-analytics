WITH pedidos_por_cliente AS (
    SELECT
        dc.customer_name,
        dc.region,
        COUNT(DISTINCT fo.order_id) AS total_pedidos,
        SUM(fo.total_amount) AS receita_total
    FROM gold.fact_orders AS fo
    JOIN gold.dim_customer AS dc
        ON fo.customer_key = dc.customer_key
    WHERE fo.is_cancelled = false
    GROUP BY dc.customer_name, dc.region
)
SELECT
    customer_name,
    region,
    total_pedidos,
    receita_total,
    RANK() OVER (ORDER BY receita_total DESC) AS ranking_receita
FROM pedidos_por_cliente
ORDER BY ranking_receita;
