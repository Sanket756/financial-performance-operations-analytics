import pandas as pd

def monthly_profitability(journal_csv, account_mapping_csv):
    """
    Requires an analyst-reviewed GL mapping file with columns:
    gl_account, account_name, account_type
    account_type must be Revenue, COGS, Operating Expense, Other Income,
    Other Expense, Asset, Liability or Equity.
    Journal local_amount uses debit-positive / credit-negative convention.
    """
    mapping = pd.read_csv(account_mapping_csv, dtype={"gl_account": str})
    required = {"gl_account", "account_type"}
    if not required.issubset(mapping.columns):
        raise ValueError(f"Account mapping must contain {sorted(required)}")
    mapping["gl_account"] = mapping["gl_account"].astype(str)
    j = pd.read_csv(journal_csv, dtype={"gl_account": str})
    j["gl_account"] = j["gl_account"].astype(str)
    j["posting_date"] = pd.to_datetime(j["posting_date"], errors="coerce")
    j["local_amount"] = pd.to_numeric(j["local_amount"], errors="coerce").fillna(0)
    j = j.merge(mapping[["gl_account", "account_type"]], on="gl_account", how="left")
    unmapped = j.loc[j["account_type"].isna(), "gl_account"].nunique()
    j = j.dropna(subset=["account_type", "posting_date"])
    j["month"] = j["posting_date"].dt.to_period("M").astype(str)
    j["revenue"] = (-j["local_amount"]).where(j["account_type"].eq("Revenue"), 0)
    j["cogs"] = j["local_amount"].where(j["account_type"].eq("COGS"), 0)
    j["operating_expense"] = j["local_amount"].where(j["account_type"].eq("Operating Expense"), 0)
    j["other_income"] = (-j["local_amount"]).where(j["account_type"].eq("Other Income"), 0)
    j["other_expense"] = j["local_amount"].where(j["account_type"].eq("Other Expense"), 0)
    out = (j.groupby(["company_code", "currency", "month"], dropna=False)
             [["revenue", "cogs", "operating_expense", "other_income", "other_expense"]]
             .sum().reset_index())
    out["gross_profit"] = out["revenue"] - out["cogs"]
    out["gross_margin_pct"] = out["gross_profit"].div(out["revenue"].replace(0, pd.NA))
    out["operating_profit"] = out["gross_profit"] - out["operating_expense"]
    out["net_profit_before_tax"] = out["operating_profit"] + out["other_income"] - out["other_expense"]
    out.attrs["unmapped_gl_accounts"] = int(unmapped)
    return out
