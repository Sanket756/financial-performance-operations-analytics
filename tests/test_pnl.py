import sys, tempfile, unittest
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from finance_ops.pnl import monthly_profitability

class TestProfitability(unittest.TestCase):
    def test_explicit_mapping_controls_pnl_signs(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            pd.DataFrame([
                {"document_id":"1","company_code":"1000","posting_date":"2024-01-01","currency":"USD","gl_account":"4000","local_amount":-1000},
                {"document_id":"2","company_code":"1000","posting_date":"2024-01-01","currency":"USD","gl_account":"5000","local_amount":400},
                {"document_id":"3","company_code":"1000","posting_date":"2024-01-01","currency":"USD","gl_account":"6000","local_amount":100},
            ]).to_csv(d/"journal.csv", index=False)
            pd.DataFrame([
                {"gl_account":"4000","account_name":"Sales","account_type":"Revenue"},
                {"gl_account":"5000","account_name":"COGS","account_type":"COGS"},
                {"gl_account":"6000","account_name":"Rent","account_type":"Operating Expense"},
            ]).to_csv(d/"mapping.csv", index=False)
            result = monthly_profitability(d/"journal.csv", d/"mapping.csv")
            self.assertAlmostEqual(result.loc[0,"revenue"],1000)
            self.assertAlmostEqual(result.loc[0,"gross_profit"],600)
            self.assertAlmostEqual(result.loc[0,"operating_profit"],500)

if __name__ == "__main__":
    unittest.main()
