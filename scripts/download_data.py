from pathlib import Path
import requests

BASE = "https://raw.githubusercontent.com/meghahonna/erp_data_sample/main/retail-output/"
FILES = [
    "journal_entries.csv",
    "subledger/ap_invoices.json",
    "subledger/ar_invoices.json",
    "subledger/inventory_positions.json",
    "treasury/cash_positions.json",
    "document_flows/payments.json",
    "master_data/vendors.json",
    "master_data/customers.json",
    "master_data/materials.json",
]
ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data" / "raw"

def main():
    DEST.mkdir(parents=True, exist_ok=True)
    for rel in FILES:
        url = BASE + rel
        target = DEST / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        target.write_bytes(response.content)
        print(f"Downloaded {rel}: {len(response.content):,} bytes")
    print("Download complete. Review upstream source and licensing before redistribution.")

if __name__ == "__main__":
    main()
