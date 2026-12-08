import json
import pandas as pd
import numpy as np

def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def amount(value):
    if isinstance(value, dict):
        value = value.get("local_amount", value.get("document_amount", value.get("amount", 0)))
    return pd.to_numeric(value, errors="coerce")

def flatten_invoices(records, kind):
    rows = []
    for x in records:
        amt = x.get("gross_amount", x.get("net_amount", 0))
        rows.append({
            "invoice_id": x.get("invoice_number"),
            "company_code": x.get("company_code"),
            "counterparty_id": x.get("customer_id") if kind == "ar" else x.get("vendor_id"),
            "counterparty": x.get("customer_name") if kind == "ar" else x.get("vendor_name"),
            "invoice_date": x.get("invoice_date"),
            "due_date": x.get("due_date"),
            "status": x.get("status"),
            "currency": (amt.get("local_currency") if isinstance(amt, dict) else x.get("currency")) or x.get("currency"),
            "invoice_amount": amount(amt),
            "amount_paid": amount(x.get("amount_paid", 0)),
            "outstanding": amount(x.get("amount_remaining", 0)),
            "payment_terms": (x.get("payment_terms") or {}).get("terms_code")
        })
    df = pd.DataFrame(rows)
    if not df.empty:
        for c in ["invoice_date", "due_date"]:
            df[c] = pd.to_datetime(df[c], errors="coerce")
        for c in ["invoice_amount", "amount_paid", "outstanding"]:
            df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
        df["outstanding"] = df["outstanding"].clip(lower=0)
        df["invoice_type"] = kind.upper()
    return df

def clean_inventory(records):
    rows = []
    for x in records:
        v = x.get("valuation") or {}
        rows.append({
            "material_id": x.get("material_id"),
            "description": x.get("description"),
            "company_code": x.get("company_code"),
            "plant": x.get("plant"),
            "storage_location": x.get("storage_location"),
            "currency": x.get("currency"),
            "quantity_on_hand": amount(x.get("quantity_on_hand")),
            "quantity_available": amount(x.get("quantity_available")),
            "reorder_point": amount(x.get("reorder_point")),
            "unit_cost": amount(v.get("unit_cost", v.get("standard_cost"))),
            "inventory_value": amount(v.get("total_value")),
            "last_movement_date": x.get("last_movement_date"),
        })
    df = pd.DataFrame(rows)
    if not df.empty:
        for c in ["quantity_on_hand", "quantity_available", "reorder_point", "unit_cost", "inventory_value"]:
            df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
        df["below_reorder_point"] = df["quantity_available"] < df["reorder_point"]
        df["zero_stock"] = df["quantity_available"] <= 0
        df["last_movement_date"] = pd.to_datetime(df["last_movement_date"], errors="coerce")
    return df

def clean_cash(records):
    df = pd.DataFrame(records)
    if df.empty:
        return df
    for c in ["opening_balance", "inflows", "outflows", "closing_balance", "available_balance"]:
        df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.sort_values(["entity_id", "currency", "date"])
    df["net_cash_flow"] = df["inflows"] - df["outflows"]
    return df
