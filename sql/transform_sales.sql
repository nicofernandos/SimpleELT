CREATE TABLE IF NOT EXISTS analytics.sales AS
SELECT
    invoice_no,
    stock_code,
    description,
    quantity,
    unit_price,
    quantity * unit_price AS revenue,
    TO_TIMESTAMP(invoice_date, 'YYYY-MM-DD HH24:MI:SS') AS invoice_ts,
    customer_id,
    country
FROM raw.online_retail
WHERE quantity > 0
  AND unit_price > 0;
