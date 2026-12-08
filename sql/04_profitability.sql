CREATE TABLE IF NOT EXISTS finance_ops.gl_account_mapping (
  gl_account TEXT PRIMARY KEY,
  account_name TEXT,
  account_type TEXT NOT NULL CHECK (account_type IN
    ('Revenue','COGS','Operating Expense','Other Income','Other Expense',
     'Asset','Liability','Equity')),
  reviewed_by TEXT,
  reviewed_at DATE
);

CREATE TABLE IF NOT EXISTS finance_ops.journal_entries (
  document_id TEXT, company_code TEXT, posting_date DATE, currency CHAR(3),
  gl_account TEXT, debit_amount NUMERIC(18,2), credit_amount NUMERIC(18,2),
  local_amount NUMERIC(18,2), business_process TEXT
);

-- Convention: local_amount is debit-positive / credit-negative.
-- Populate gl_account_mapping only after finance review.
CREATE OR REPLACE VIEW finance_ops.v_monthly_profitability AS
WITH mapped AS (
  SELECT j.company_code, j.currency,
         DATE_TRUNC('month', j.posting_date)::date AS month,
         m.account_type,
         j.local_amount
  FROM finance_ops.journal_entries j
  JOIN finance_ops.gl_account_mapping m USING (gl_account)
)
SELECT company_code, currency, month,
       SUM(CASE WHEN account_type='Revenue' THEN -local_amount ELSE 0 END) AS revenue,
       SUM(CASE WHEN account_type='COGS' THEN local_amount ELSE 0 END) AS cogs,
       SUM(CASE WHEN account_type='Operating Expense' THEN local_amount ELSE 0 END) AS operating_expense,
       SUM(CASE WHEN account_type='Other Income' THEN -local_amount ELSE 0 END) AS other_income,
       SUM(CASE WHEN account_type='Other Expense' THEN local_amount ELSE 0 END) AS other_expense,
       SUM(CASE WHEN account_type='Revenue' THEN -local_amount ELSE 0 END)
       - SUM(CASE WHEN account_type='COGS' THEN local_amount ELSE 0 END) AS gross_profit
FROM mapped
GROUP BY company_code, currency, month;
