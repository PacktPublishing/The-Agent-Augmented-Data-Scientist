-- SQLite. One row per eligible customer, including customers with no purchases.
-- Rule: shared rules in cascade_goods/context/metric_registry.md.
-- Run keys_and_joins.sql first: customers with blank or invalid exclusion fields are left out here.
SELECT c.customer_id
FROM customers AS c
WHERE lower(trim(CAST(c.is_test_account AS TEXT))) IN ('false', '0')
    AND trim(c.email_domain) <> ''
    AND lower(trim(c.email_domain)) NOT IN ('cascadegoods.com', 'qa.cascadegoods.test');
