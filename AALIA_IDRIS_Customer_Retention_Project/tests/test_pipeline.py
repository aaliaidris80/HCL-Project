import sys
from pathlib import Path
import unittest
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.prepare_data import load_data, clean_orders

class PipelineTests(unittest.TestCase):
    def test_order_ids_are_unique_after_cleaning(self):
        orders, _ = load_data()
        clean = clean_orders(orders)
        self.assertTrue(clean.order_id.is_unique)

    def test_cleaned_rows_have_valid_quantity(self):
        orders, _ = load_data()
        clean = clean_orders(orders)
        self.assertTrue((clean.quantity > 0).all())

    def test_customer_references_exist(self):
        orders, customers = load_data()
        clean = clean_orders(orders)
        self.assertTrue(set(clean.customer_id).issubset(set(customers.customer_id)))

if __name__ == "__main__":
    unittest.main()
