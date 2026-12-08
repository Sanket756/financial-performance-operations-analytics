# Power BI dashboard build guide

## Import
1. Run python scripts/download_data.py and python run_pipeline.py.
2. In Power BI Desktop, import CSVs from data/processed/: ar_invoices.csv, ap_invoices.csv, inventory.csv, cash_positions.csv, ar_ageing.csv, ap_ageing.csv.
3. Set date columns to Date, monetary / quantity columns to Decimal Number, and IDs to Text.
4. Create a Date table and relate it to invoice dates, due dates and cash dates as needed. Use inactive date relationships for alternative date analysis.
5. Keep Company and Currency as slicers. Do not add a visual that sums different currencies together.

## Suggested pages
- Executive overview: AR overdue, AP overdue, inventory value, latest cash balance, net cash flow.
- Receivables: ageing bands, top overdue customers, due-date trend, disputed/open invoice table if source fields permit.
- Payables: upcoming payment ladder, overdue supplier exposure, supplier concentration.
- Liquidity: daily cash balance and inflows/outflows by entity/currency.
- Inventory: inventory value by plant/material, below-reorder exceptions, zero-stock list.

## Model
Use separate fact tables for AR, AP, inventory snapshots and cash positions. Dimensions: Date, Company, Currency, Customer, Vendor, Material, Plant. Avoid joining AR and AP fact tables directly. Use one-to-many dimension relationships.

## Measures
Copy measures.dax into Power BI. Add currency/company context to every financial visual. A .pbix is not included because Power BI Desktop is a Windows application and cannot be authored in this execution environment.
