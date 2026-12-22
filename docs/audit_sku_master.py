
import csv
from collections import Counter

FILE = "data/raw/09_sku_master.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== SKU MASTER AUDIT ==========")

print("Total SKUs:", len(rows))

print("\nProduct category distribution:")
print(Counter(row["product_category"] for row in rows))

print("\nHandling requirement distribution:")
print(Counter(row["handling_requirement"] for row in rows))

print("\nActive status distribution:")
print(Counter(row["active_status"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    if count:
        print(column, ":", count)

print("\nInvalid unit costs:")
invalid_cost = [
    row["sku_id"] for row in rows
    if float(row["unit_cost_inr"]) < 0
]
print("Count:", len(invalid_cost))

print("\nInvalid temperature ranges:")
invalid_temp = []

for row in rows:
    minimum = row["temperature_min_c"].strip()
    maximum = row["temperature_max_c"].strip()

    if minimum and maximum:
        if float(minimum) > float(maximum):
            invalid_temp.append(row["sku_id"])

print("Count:", len(invalid_temp))
print("Examples:", invalid_temp[:10])

print("\nDuplicate SKU IDs:")
ids = [row["sku_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\n========== AUDIT COMPLETE ==========")
