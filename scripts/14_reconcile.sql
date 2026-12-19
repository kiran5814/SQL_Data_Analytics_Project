-- Use all fact rows, including the undated lines.
SELECT COUNT_BIG(*) AS lines, COUNT(DISTINCT f.order_number) AS orders,
       COUNT(DISTINCT f.customer_key) AS customers, COUNT(DISTINCT f.product_key) AS products_sold,
       COUNT(*) - COUNT(f.order_date) AS undated_lines,
       SUM(f.sales_amount) AS sales,
       SUM(f.sales_amount - f.quantity * p.cost) AS gross_profit,
       COUNT(*) - COUNT(p.cost) AS missing_cost_lines
FROM gold.fact_sales f LEFT JOIN gold.dim_products p ON p.product_key = f.product_key;
SELECT COUNT(DISTINCT product_key) AS catalog_products FROM gold.dim_products;
