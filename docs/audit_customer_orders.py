
import csv
from collections import Counter
from datetime import datetime

FILE = "data/raw/06_customer_orders_sla.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== CUSTOMER ORDER AUDIT ==========")

print("Total orders:", len(rows))

print("\nOrder status distribution:")
print(Counter(row["order_status"] for row in rows))

print("\nPriority distribution:")
print(Counter(row["priority"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    if count:
        print(column, ":", count)

print("\nInvalid quantities:")
invalid_qty = [
    row["order_id"] for row in rows
    if int(row["quantity"]) <= 0
]
print("Count:", len(invalid_qty))
print("Examples:", invalid_qty[:10])

print("\nInvalid order dates:")
invalid_dates = []

for row in rows:
    order_date = datetime.fromisoformat(
        row["order_date_utc"].replace("Z", "+00:00")
    )
    committed_date = datetime.fromisoformat(
        row["committed_delivery_utc"].replace("Z", "+00:00")
    )

    if committed_date <= order_date:
        invalid_dates.append(row["order_id"])

print("Count:", len(invalid_dates))
print("Examples:", invalid_dates[:10])

print("\nInvalid penalty values:")
invalid_penalties = [
    row["order_id"] for row in rows
    if float(row["penalty_clause_inr_per_day"]) < 0
]
print("Count:", len(invalid_penalties))

print("\nDuplicate order IDs:")
ids = [row["order_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\n========== AUDIT COMPLETE ==========")
