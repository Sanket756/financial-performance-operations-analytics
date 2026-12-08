from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils.dataframe import dataframe_to_rows
from .transform import load_json, flatten_invoices, clean_inventory, clean_cash
from .kpis import ageing, currency_totals, inventory_exceptions, cash_summary

def save_df(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)

def build_excel(sheets, path):
    wb = Workbook()
    wb.remove(wb.active)
    for name, df in sheets.items():
        ws = wb.create_sheet(name[:31])
        for row in dataframe_to_rows(df, index=False, header=True):
            ws.append(row)
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        for cell in ws[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="17365D")
            cell.alignment = Alignment(horizontal="center")
        for col in ws.columns:
            letter = col[0].column_letter
            width = min(max(max(len(str(c.value or "")) for c in col[:100]) + 2, 12), 32)
            ws.column_dimensions[letter].width = width
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)

def run(root):
    raw = root / "data/raw"
    processed = root / "data/processed"
    out = root / "outputs"
    required = [
        raw/"subledger/ap_invoices.json", raw/"subledger/ar_invoices.json",
        raw/"subledger/inventory_positions.json", raw/"treasury/cash_positions.json"
    ]
    missing = [str(p.relative_to(root)) for p in required if not p.exists()]
    if missing:
        raise FileNotFoundError("Missing source data. Run python scripts/download_data.py. Missing: " + ", ".join(missing))

    ap = flatten_invoices(load_json(required[0]), "ap")
    ar = flatten_invoices(load_json(required[1]), "ar")
    inv = clean_inventory(load_json(required[2]))
    cash = clean_cash(load_json(required[3]))
    as_of = max([x for x in [ap["due_date"].max(), ar["due_date"].max(), cash["date"].max()] if pd.notna(x)])
    ap_age = ageing(ap, as_of)
    ar_age = ageing(ar, as_of)
    inv_exc = inventory_exceptions(inv)
    cash_kpi = cash_summary(cash)
    ar_kpi = currency_totals(ar_age, "overdue_amount")
    ap_kpi = currency_totals(ap_age, "overdue_amount")

    datasets = {
        "ap_invoices": ap, "ar_invoices": ar, "ap_ageing": ap_age,
        "ar_ageing": ar_age, "inventory": inv, "inventory_exceptions": inv_exc,
        "cash_positions": cash, "cash_summary": cash_kpi,
        "ar_overdue_by_currency": ar_kpi, "ap_overdue_by_currency": ap_kpi
    }
    for name, df in datasets.items():
        save_df(df, processed/f"{name}.csv")

    sns.set_theme(style="whitegrid")
    if not cash.empty:
        fig, ax = plt.subplots(figsize=(11, 5))
        for (entity, currency), g in cash.groupby(["entity_id", "currency"]):
            g = g.sort_values("date")
            ax.plot(g["date"], g["closing_balance"], label=f"{entity} · {currency}")
        ax.set_title("Daily closing cash balance")
        ax.set_ylabel("Balance (native currency)")
        ax.legend()
        fig.tight_layout()
        (out/"charts").mkdir(parents=True, exist_ok=True)
        fig.savefig(out/"charts/cash_balance.png", dpi=160)
        plt.close(fig)

    if not ar_age.empty:
        fig, ax = plt.subplots(figsize=(9, 5))
        ar_plot = ar_age.groupby(["currency", "ageing_bucket"], observed=False)["outstanding"].sum().reset_index()
        sns.barplot(data=ar_plot, x="ageing_bucket", y="outstanding", hue="currency", ax=ax)
        ax.set_title("Accounts receivable ageing (native currency)")
        fig.tight_layout()
        fig.savefig(out/"charts/ar_ageing.png", dpi=160)
        plt.close(fig)

    summary = {
        "analysis_as_of": str(as_of.date()),
        "ap_invoice_rows": int(len(ap)), "ar_invoice_rows": int(len(ar)),
        "inventory_positions": int(len(inv)), "cash_position_rows": int(len(cash)),
        "ap_overdue_native_currency": ap_kpi.to_dict(orient="records"),
        "ar_overdue_native_currency": ar_kpi.to_dict(orient="records"),
        "inventory_below_reorder_count": int(inv["below_reorder_point"].sum()) if not inv.empty else 0,
        "zero_stock_count": int(inv["zero_stock"].sum()) if not inv.empty else 0,
        "note": "Currency totals are intentionally not combined. Synthetic ERP data; validate upstream mappings before business use."
    }
    out.mkdir(parents=True, exist_ok=True)
    (out/"kpi_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    build_excel({
        "AR Ageing": ar_age, "AP Ageing": ap_age,
        "Inventory": inv, "Inventory Exceptions": inv_exc,
        "Cash Positions": cash, "Cash Summary": cash_kpi
    }, out/"financial_operations_report.xlsx")
    if not ar_age.empty:
        fig = px.bar(ar_age, x="ageing_bucket", y="outstanding", color="currency",
                     title="AR ageing by currency", barmode="group",
                     hover_data=["invoice_id", "counterparty", "days_past_due"])
        fig.write_html(out/"financial_operations_dashboard.html", include_plotlyjs="cdn")
    print(json.dumps(summary, indent=2))
    print(f"Outputs written to {out}")
