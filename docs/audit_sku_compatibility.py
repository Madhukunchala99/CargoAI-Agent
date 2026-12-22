
import csv

FILE = "data/raw/09_sku_master.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

valid_skus = {row["sku_id"] for row in rows}

invalid_refs = []

for row in rows:
    compatible = row["compatible_sku_ids"].strip()

    if compatible:
        sku_ids = [
            sku.strip()
            for sku in compatible.split(",")
            if sku.strip()
        ]

        for sku in sku_ids:
            if sku not in valid_skus:
                invalid_refs.append((row["sku_id"], sku))

print("========== SKU COMPATIBILITY AUDIT ==========")
print("Total SKUs:", len(rows))
print("Invalid compatibility references:", len(invalid_refs))
print("Examples:", invalid_refs[:10])
print("========== AUDIT COMPLETE ==========")
