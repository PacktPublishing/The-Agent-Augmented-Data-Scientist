"""Small cases the shared queries should catch, independent of the CG data."""
from pathlib import Path
import sqlite3
import unittest

CHECKS = Path(__file__).resolve().parents[1] / 'execution' / 'checks'


class QueryChecks(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.executescript('''
            CREATE TABLE customers(customer_id TEXT, is_test_account TEXT, email_domain TEXT);
            CREATE TABLE orders(order_id TEXT, customer_id TEXT);
            CREATE TABLE order_items(order_item_id TEXT, order_id TEXT);
            INSERT INTO customers VALUES ('buyer', 'False', 'gmail.com'), ('no_orders', 'False', 'gmail.com'),
                ('flagged', 'True', 'gmail.com'), ('staff', 'False', ' CascadeGoods.COM ');
            INSERT INTO orders VALUES ('o1', 'buyer');
            INSERT INTO order_items VALUES ('i1', 'o1');
        ''')

    def run_query(self, name):
        return self.db.execute((CHECKS / name).read_text()).fetchall()

    def test_eligible_customers_keep_those_without_orders(self):
        self.assertEqual(sorted(self.run_query('eligible_customers.sql')), [('buyer',), ('no_orders',)])

    def test_clean_tables_have_no_problems(self):
        self.assertTrue(all(count == 0 for _, count in self.run_query('keys_and_joins.sql')))

    def test_key_and_join_problems_are_counted(self):
        self.db.executescript('''
            INSERT INTO customers VALUES ('buyer', 'False', 'gmail.com'), (NULL, 'maybe', NULL);
            INSERT INTO orders VALUES ('o1', 'buyer'), ('o2', 'unknown'), ('', 'buyer');
            INSERT INTO order_items VALUES ('i1', 'o1'), ('i2', 'nowhere'), (NULL, 'o1'), ('', 'o1'), ('  ', 'o1');
        ''')
        self.assertEqual(dict(self.run_query('keys_and_joins.sql')), {
            'customers: blank customer_id': 1,
            'customers: repeated customer_id': 1,
            'customers: blank or invalid exclusion field': 1,
            'orders: blank order_id': 1,
            'orders: repeated order_id': 1,
            'orders: no matching customer': 1,
            'order_items: blank order_item_id': 3,
            'order_items: repeated order_item_id': 1,
            'order_items: no matching order': 1,
            'orders: no item records': 2,
        })


if __name__ == '__main__':
    unittest.main()
