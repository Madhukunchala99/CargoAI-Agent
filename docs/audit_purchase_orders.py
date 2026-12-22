
import csv
from collections import Counter
from datetime import datetime

FILE = "data/raw/07_purchase_orders.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== PURCHASE ORDER AUDIT ==========")

print("Total purchase orders:", len(rows))

print("\nPO status distribution:")
print(Counter(row["order_status"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    if count:
        print(column, ":", count)

print("\nInvalid quantities:")
invalid_qty = [
    row["po_id"] for row in rows
    if int(row["quantity"]) <= 0
]
print("Count:", len(invalid_qty))

print("\nInvalid unit costs:")
invalid_cost = [
    row["po_id"] for row in rows
    if float(row["unit_cost_inr"]) < 0
]
print("Count:", len(invalid_cost))

print("\nInvalid date ranges:")
invalid_dates = []

for row in rows:
    order_date = datetime.fromisoformat(
        row["order_date_utc"].replace("Z", "+00:00")
    )
    expected_date = datetime.fromisoformat(
        row["expected_delivery_utc"].replace("Z", "+00:00")
    )

    if expected_date <= order_date:
        invalid_dates.append(row["po_id"])

print("Count:", len(invalid_dates))
print("Examples:", invalid_dates[:10])

print("\nDuplicate PO IDs:")
ids = [row["po_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\n========== AUDIT COMPLETE ==========")
