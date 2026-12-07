SELECT
    dp.category,
    dp.product_name,
    SUM(fo.quantity) AS quantidade_vendida,
    SUM(fo.line_amount) AS receita_total
FROM gold.fact_order_items AS fo
JOIN gold.dim_product AS dp
    ON fo.product_key = dp.product_key
WHERE fo.is_cancelled = false
GROUP BY dp.category, dp.product_name
ORDER BY receita_total DESC;
