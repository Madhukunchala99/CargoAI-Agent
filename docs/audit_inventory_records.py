
import csv
from collections import Counter
from datetime import datetime

FILE = "data/raw/10_inventory_records.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== INVENTORY RECORDS AUDIT ==========")

print("Total records:", len(rows))

print("\nHub distribution:")
print(Counter(row["hub_id"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    if count:
        print(column, ":", count)

print("\nAvailable quantity mismatches:")
mismatches = []

for row in rows:
    expected = (
        int(row["on_hand_quantity"])
        - int(row["reserved_quantity"])
    )

    if expected != int(row["available_quantity"]):
        mismatches.append(row["inventory_record_id"])

print("Count:", len(mismatches))

print("\nInvalid inventory quantities:")
invalid = []

for row in rows:
    if (
        int(row["on_hand_quantity"]) < 0
        or int(row["reserved_quantity"]) < 0
        or int(row["available_quantity"]) < 0
        or int(row["safety_stock_quantity"]) < 0
        or float(row["daily_consumption_units"]) < 0
    ):
        invalid.append(row["inventory_record_id"])

print("Count:", len(invalid))

print("\nDuplicate inventory IDs:")
ids = [row["inventory_record_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\nInvalid inventory timestamps:")
invalid_dates = []

for row in rows:
    try:
        datetime.fromisoformat(
            row["inventory_as_of_utc"].replace("Z", "+00:00")
        )
    except ValueError:
        invalid_dates.append(row["inventory_record_id"])

print("Count:", len(invalid_dates))

print("\n========== AUDIT COMPLETE ==========")
