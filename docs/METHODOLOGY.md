# Methodology and controls

1. Source acquisition downloads selected ERP JSON/CSV records from the upstream public GitHub repository. Raw source files remain local and are gitignored.
2. Cleaning normalizes nested amount objects to local amount when available; numeric conversion is coercive; invalid dates become null; negative outstanding balances are floored at zero for ageing outputs.
3. Ageing uses the latest available source due/cash date, not today's date, for a reproducible snapshot.
4. Every financial aggregation groups by company and currency. Cross-currency totals require an FX rate table and approved conversion date.
5. Reorder alerts compare available quantity to reorder point; inventory valuation uses source total value. Turnover is not estimated without COGS and comparable average inventory.
6. Cash movement uses source inflows/outflows; daily closing balance may differ from opening + inflows - outflows where timing or reconciliation effects exist. Investigate differences rather than silently adjusting.
7. Journal account-type mapping is not assumed from account-code prefixes. A validated chart-of-accounts mapping is required before calculating P&L / gross margin.
