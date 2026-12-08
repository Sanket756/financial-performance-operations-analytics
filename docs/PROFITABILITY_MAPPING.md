# Profitability mapping control

The journal file is a double-entry ledger with local debit-positive / credit-negative amounts.
The source chart-of-accounts JSON is stored upstream using Git LFS and is not included in this project.
Therefore the project intentionally does not infer P&L classification from GL account-code ranges.

Before running the P&L module:
1. Obtain the chart of accounts from the upstream dataset owner.
2. Review each GL account with a finance/accounting subject-matter reviewer.
3. Populate config/account_mapping_template.csv with gl_account, account_name, and one of:
   Revenue, COGS, Operating Expense, Other Income, Other Expense, Asset, Liability, Equity.
4. Save the completed file as config/account_mapping.csv.
5. Run monthly_profitability() from finance_ops.pnl.

The module reports revenue, COGS, gross profit, gross margin, operating expenses, operating profit and net profit before tax by company, currency and month. It drops unmapped GL rows and records their distinct account count in DataFrame.attrs; review coverage before using results.
