-- SQLite. Key and join checks on the source tables. Every count should be zero, or explained.
SELECT 'customers: blank customer_id' AS check_name,
    COUNT(*) AS records
FROM customers WHERE customer_id IS NULL OR trim(customer_id) = ''
UNION ALL
SELECT 'customers: repeated customer_id', COUNT(customer_id) - COUNT(DISTINCT customer_id)
FROM customers
UNION ALL
SELECT 'customers: blank or invalid exclusion field', COUNT(*)
FROM customers
WHERE is_test_account IS NULL
    OR lower(trim(CAST(is_test_account AS TEXT))) NOT IN ('true', 'false', '1', '0')
    OR email_domain IS NULL
    OR trim(email_domain) = ''
UNION ALL
SELECT 'orders: blank order_id', COUNT(*)
FROM orders WHERE order_id IS NULL OR trim(order_id) = ''
UNION ALL
SELECT 'orders: repeated order_id', COUNT(order_id) - COUNT(DISTINCT order_id)
FROM orders
UNION ALL
SELECT 'orders: no matching customer', COUNT(*)
FROM orders AS o
WHERE NOT EXISTS (SELECT 1 FROM customers AS c WHERE c.customer_id = o.customer_id)
UNION ALL
SELECT 'order_items: blank order_item_id', COUNT(*)
FROM order_items WHERE order_item_id IS NULL OR trim(order_item_id) = ''
UNION ALL
SELECT 'order_items: repeated order_item_id', COUNT(order_item_id) - COUNT(DISTINCT order_item_id)
FROM order_items
UNION ALL
SELECT 'order_items: no matching order', COUNT(*)
FROM order_items AS i
WHERE NOT EXISTS (SELECT 1 FROM orders AS o WHERE o.order_id = i.order_id)
UNION ALL
SELECT 'orders: no item records', COUNT(*)
FROM orders AS o
WHERE NOT EXISTS (SELECT 1 FROM order_items AS i WHERE i.order_id = o.order_id);
