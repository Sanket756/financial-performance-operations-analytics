# Financial Performance & Operations Intelligence System

An end-to-end finance and operations analytics portfolio project built with Python, PostgreSQL, Excel and Power BI.

> **Data honesty:** The upstream ERP corpus is synthetic, not audited company data. It is designed to resemble ERP processes. The repository does not bundle upstream source data; run the downloader to retrieve selected public files from the source repository. No real company performance claim should be inferred from this dataset.

## Business questions
- How are revenue, operating expenses and gross margin moving over time?
- Which customers have overdue receivables, and what is the receivables ageing profile?
- Which suppliers and invoices create near-term cash commitments?
- What do cash balances and inflows/outflows indicate about liquidity?
- Which inventory items are below reorder point, overstocked, or tying up value?

## Stack
Python (Pandas, NumPy, Matplotlib, Seaborn), PostgreSQL, Excel (PivotTable-ready tables / Power Query-ready CSVs), Power BI (DAX + model guide), Jupyter.

## Data source and scope
Source: [meghahonna/erp_data_sample](https://github.com/meghahonna/erp_data_sample), especially `retail-output/`. Its README describes a 12-month 2024 ERP corpus with journal entries, AP/AR subledgers, payments, cash positions, inventory positions, vendors, customers and materials. The upstream README describes it as synthetic. The source repository currently has no explicit licence file visible at its root, so this project downloads source files on demand and does **not** redistribute the upstream raw dataset.

Selected source files: journal entries, AP/AR invoices, inventory positions, cash positions, payments, vendors, customers and materials.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/download_data.py
python run_pipeline.py
python -m unittest discover -s tests -v
```

Outputs are written to `data/processed/` and `outputs/`: cleaned AP/AR/inventory/cash data, KPI summaries, ageing and inventory exceptions, charts, an Excel workbook and an interactive HTML dashboard.

## Important controls
- Synthetic data is for demonstrating workflow, not making claims about a real business.
- Financial aggregations preserve company and currency; do not sum currencies without conversion.
- AR/AP ageing uses due dates and outstanding balances.
- Inventory reorder alerts compare available quantity with reorder point.
- Inventory turnover is unavailable unless period COGS and comparable average inventory are both available.
- P&L requires an analyst-reviewed GL account mapping. The project does not infer account types from account-code ranges.
- Power BI `.pbix` is not included; DAX and a Desktop build guide are provided. Excel outputs are filter-ready; PivotTables/Power Query refresh are configured in Excel Desktop.
- End-to-end source download and processing must be run locally; unit tests cover deterministic transformations.

## Project structure
- `src/finance_ops/`: ETL, KPI calculations, profitability and report generation
- `scripts/`: source data acquisition
- `sql/`: PostgreSQL schema, views and analysis queries
- `excel/`: Excel and Power Query guide
- `powerbi/`: DAX measures and dashboard build guide
- `notebooks/`: Jupyter workflow
- `docs/`: methodology, data dictionary and recommendations
- `tests/`: unit tests

See `docs/` for methodology, assumptions and limitations.