CREATE OR REPLACE VIEW finance_ops.v_ar_ageing AS
SELECT *, GREATEST(CURRENT_DATE - due_date, 0) AS days_past_due,
       CASE WHEN due_date >= CURRENT_DATE THEN 'Current'
            WHEN CURRENT_DATE - due_date <= 30 THEN '1-30'
            WHEN CURRENT_DATE - due_date <= 60 THEN '31-60'
            WHEN CURRENT_DATE - due_date <= 90 THEN '61-90'
            ELSE '90+' END AS ageing_bucket
FROM finance_ops.ar_invoices
WHERE outstanding > 0;

CREATE OR REPLACE VIEW finance_ops.v_ap_ageing AS
SELECT *, GREATEST(CURRENT_DATE - due_date, 0) AS days_past_due,
       CASE WHEN due_date >= CURRENT_DATE THEN 'Current'
            WHEN CURRENT_DATE - due_date <= 30 THEN '1-30'
            WHEN CURRENT_DATE - due_date <= 60 THEN '31-60'
            WHEN CURRENT_DATE - due_date <= 90 THEN '61-90'
            ELSE '90+' END AS ageing_bucket
FROM finance_ops.ap_invoices
WHERE outstanding > 0;

CREATE OR REPLACE VIEW finance_ops.v_inventory_reorder_alerts AS
SELECT * FROM finance_ops.inventory
WHERE below_reorder_point OR zero_stock;

CREATE OR REPLACE VIEW finance_ops.v_cash_daily AS
SELECT entity_id, currency, date,
       SUM(inflows) AS inflows, SUM(outflows) AS outflows,
       SUM(inflows - outflows) AS net_cash_flow,
       SUM(closing_balance) AS closing_balance
FROM finance_ops.cash_positions
GROUP BY entity_id, currency, date;
