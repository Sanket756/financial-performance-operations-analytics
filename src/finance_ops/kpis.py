import pandas as pd
import numpy as np

def ageing(df, as_of=None):
    out = df.copy()
    as_of = pd.Timestamp(as_of or pd.Timestamp.today().normalize())
    out["days_past_due"] = (as_of - out["due_date"]).dt.days
    out["overdue_amount"] = np.where((out["days_past_due"] > 0) & (out["outstanding"] > 0), out["outstanding"], 0.0)
    bins = [-10**9, 0, 30, 60, 90, 10**9]
    labels = ["Current", "1-30", "31-60", "61-90", "90+"]
    out["ageing_bucket"] = pd.cut(out["days_past_due"], bins=bins, labels=labels)
    return out

def currency_totals(df, value_col):
    if df.empty:
        return pd.DataFrame(columns=["company_code", "currency", value_col])
    return df.groupby(["company_code", "currency"], dropna=False)[value_col].sum().reset_index()

def inventory_exceptions(df):
    if df.empty:
        return df.copy()
    return df.loc[df["below_reorder_point"] | df["zero_stock"]].sort_values("inventory_value", ascending=False)

def cash_summary(df):
    if df.empty:
        return pd.DataFrame()
    return (df.groupby(["entity_id", "currency"], dropna=False)
              .agg(latest_closing_balance=("closing_balance", "last"),
                   total_inflows=("inflows", "sum"),
                   total_outflows=("outflows", "sum"),
                   net_cash_flow=("net_cash_flow", "sum"))
              .reset_index())
