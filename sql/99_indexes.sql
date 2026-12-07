CREATE INDEX IF NOT EXISTS idx_bronze_orders_order_id ON bronze.orders(order_id);
CREATE INDEX IF NOT EXISTS idx_bronze_orders_customer_id ON bronze.orders(customer_id);
CREATE INDEX IF NOT EXISTS idx_silver_orders_order_date ON silver.orders(order_date);
CREATE INDEX IF NOT EXISTS idx_gold_fact_orders_date_key ON gold.fact_orders(date_key);
CREATE INDEX IF NOT EXISTS idx_gold_fact_orders_customer_key ON gold.fact_orders(customer_key);
CREATE INDEX IF NOT EXISTS idx_gold_fact_items_product_key ON gold.fact_order_items(product_key);
