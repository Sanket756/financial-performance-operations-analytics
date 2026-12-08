-- Never aggregate across currencies without an approved FX conversion table.
-- 1. AR ageing by legal entity and currency
SELECT company_code, currency, ageing_bucket, SUM(outstanding) AS open_ar
FROM finance_ops.v_ar_ageing
GROUP BY company_code, currency, ageing_bucket
ORDER BY company_code, currency, ageing_bucket;

-- 2. Largest overdue customer exposures
SELECT company_code, currency, counterparty, SUM(outstanding) AS overdue_balance,
       MAX(days_past_due) AS oldest_days_past_due
FROM finance_ops.v_ar_ageing
WHERE days_past_due > 0
GROUP BY company_code, currency, counterparty
ORDER BY overdue_balance DESC;

-- 3. AP due in the next 14 days
SELECT company_code, currency, counterparty, invoice_id, due_date, outstanding
FROM finance_ops.ap_invoices
WHERE outstanding > 0 AND due_date BETWEEN CURRENT_DATE AND CURRENT_DATE + 14
ORDER BY due_date, outstanding DESC;

-- 4. Inventory replenishment candidates
SELECT company_code, plant, material_id, description, quantity_available,
       reorder_point, inventory_value
FROM finance_ops.v_inventory_reorder_alerts
ORDER BY inventory_value DESC;

-- 5. Cash movement trend by entity/currency
SELECT entity_id, currency, date, SUM(inflows) inflows, SUM(outflows) outflows,
       SUM(inflows-outflows) net_cash_flow
FROM finance_ops.cash_positions
GROUP BY entity_id, currency, date
ORDER BY entity_id, currency, date;
