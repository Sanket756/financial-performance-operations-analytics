# Data dictionary

| Dataset | Field | Meaning |
|---|---|---|
| AP / AR | invoice_id | Source invoice identifier |
| AP / AR | company_code | Legal entity / company code |
| AP / AR | counterparty | Vendor or customer display name |
| AP / AR | invoice_date | Invoice date |
| AP / AR | due_date | Contractual due date |
| AP / AR | invoice_amount | Invoice gross amount |
| AP / AR | amount_paid | Amount paid / received |
| AP / AR | outstanding | Remaining invoice balance |
| AP / AR | currency | Currency provided by source |
| Inventory | quantity_available | Available stock quantity |
| Inventory | reorder_point | Replenishment threshold |
| Inventory | inventory_value | Source-valued inventory balance |
| Cash | inflows / outflows | Recorded cash movements |
| Cash | closing_balance | Source closing balance |
| Cash | net_cash_flow | Inflows less outflows |

Raw data may include additional columns and nested objects not represented in this curated export. Inventory currency is null unless supplied by the source; do not assume USD or combine values across entities until currency mapping is validated.
