
import csv
from collections import Counter
from datetime import date

FILE = "data/raw/12_freight_rate_cost_records.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== FREIGHT RATE AUDIT ==========")

print("Total freight records:", len(rows))

print("\nTransport mode distribution:")
print(Counter(row["mode"] for row in rows))

print("\nCurrency distribution:")
print(Counter(row["currency"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    if count:
        print(column, ":", count)

cost_columns = [
    "base_rate_inr",
    "expedite_surcharge_inr",
    "demurrage_per_day_inr",
    "detention_per_day_inr"
]

print("\nInvalid cost values:")
invalid_costs = []

for row in rows:
    for column in cost_columns:
        if float(row[column]) < 0:
            invalid_costs.append((row["freight_rate_id"], column))

print("Count:", len(invalid_costs))
print("Examples:", invalid_costs[:10])

print("\nInvalid effective date ranges:")
invalid_dates = []

for row in rows:
    start = date.fromisoformat(row["effective_from"])
    end = date.fromisoformat(row["effective_to"])

    if end < start:
        invalid_dates.append(row["freight_rate_id"])

print("Count:", len(invalid_dates))
print("Examples:", invalid_dates[:10])

print("\nDuplicate freight rate IDs:")
ids = [row["freight_rate_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\n========== AUDIT COMPLETE ==========")
