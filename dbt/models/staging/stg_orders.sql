SELECT
    order_id,
    customer_id,
    CAST(order_date AS date) AS order_date,
    status,
    total_amount
FROM bronze.orders
WHERE status IN ('created', 'paid', 'shipped', 'delivered', 'cancelled')
  AND total_amount >= 0
