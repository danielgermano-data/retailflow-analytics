SELECT
    dt.year,
    dt.month,
    SUM(fo.total_amount) AS receita_total,
    COUNT(DISTINCT fo.order_id) AS total_pedidos
FROM gold.fact_orders AS fo
JOIN gold.dim_time AS dt
    ON fo.date_key = dt.date_key
WHERE fo.is_cancelled = false
GROUP BY dt.year, dt.month
ORDER BY dt.year, dt.month;
