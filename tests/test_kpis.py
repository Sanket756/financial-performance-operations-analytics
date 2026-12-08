import sys
import unittest
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from finance_ops.kpis import ageing, currency_totals, inventory_exceptions

class TestKPIs(unittest.TestCase):
    def test_ageing_flags_overdue_only(self):
        df = pd.DataFrame({
            "due_date": pd.to_datetime(["2024-01-01", "2024-02-01"]),
            "outstanding": [100.0, 50.0]
        })
        result = ageing(df, "2024-01-15")
        self.assertEqual(result.loc[0, "days_past_due"], 14)
        self.assertEqual(result.loc[0, "overdue_amount"], 100.0)
        self.assertEqual(result.loc[1, "overdue_amount"], 0.0)

    def test_currency_totals_never_mix_currency(self):
        df = pd.DataFrame({
            "company_code": ["1000", "1000", "2000"],
            "currency": ["USD", "EUR", "USD"],
            "overdue_amount": [10, 20, 30]
        })
        result = currency_totals(df, "overdue_amount")
        self.assertEqual(len(result), 3)
        self.assertEqual(result["overdue_amount"].sum(), 60)

    def test_inventory_exceptions(self):
        df = pd.DataFrame({
            "below_reorder_point": [True, False],
            "zero_stock": [False, False],
            "inventory_value": [100, 200]
        })
        self.assertEqual(len(inventory_exceptions(df)), 1)

if __name__ == "__main__":
    unittest.main()
