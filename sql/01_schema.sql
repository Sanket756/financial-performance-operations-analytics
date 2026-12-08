CREATE SCHEMA IF NOT EXISTS finance_ops;

CREATE TABLE IF NOT EXISTS finance_ops.ar_invoices (
  invoice_id TEXT, company_code TEXT, counterparty_id TEXT, counterparty TEXT,
  invoice_date DATE, due_date DATE, status TEXT, currency CHAR(3),
  invoice_amount NUMERIC(18,2), amount_paid NUMERIC(18,2), outstanding NUMERIC(18,2),
  payment_terms TEXT
);
CREATE TABLE IF NOT EXISTS finance_ops.ap_invoices (LIKE finance_ops.ar_invoices INCLUDING ALL);
CREATE TABLE IF NOT EXISTS finance_ops.inventory (
  material_id TEXT, description TEXT, company_code TEXT, plant TEXT,
  storage_location TEXT, currency CHAR(3), quantity_on_hand NUMERIC(18,3),
  quantity_available NUMERIC(18,3), reorder_point NUMERIC(18,3),
  unit_cost NUMERIC(18,2), inventory_value NUMERIC(18,2),
  below_reorder_point BOOLEAN, zero_stock BOOLEAN
);
CREATE TABLE IF NOT EXISTS finance_ops.cash_positions (
  id TEXT, entity_id TEXT, bank_account_id TEXT, currency CHAR(3), date DATE,
  opening_balance NUMERIC(18,2), inflows NUMERIC(18,2), outflows NUMERIC(18,2),
  closing_balance NUMERIC(18,2), available_balance NUMERIC(18,2),
  net_cash_flow NUMERIC(18,2)
);
