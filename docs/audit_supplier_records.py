
import csv
from collections import Counter

FILE = "data/raw/08_supplier_records.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== SUPPLIER AUDIT ==========")

print("Total suppliers:", len(rows))

print("\nQualification status:")
print(Counter(row["qualification_status"] for row in rows))

print("\nCountry distribution:")
print(Counter(row["country"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    if count:
        print(column, ":", count)

print("\nInvalid lead times:")
invalid_lead = [
    row["supplier_id"] for row in rows
    if float(row["average_lead_time_days"]) <= 0
]
print("Count:", len(invalid_lead))

print("\nInvalid monthly capacity:")
invalid_capacity = [
    row["supplier_id"] for row in rows
    if int(row["monthly_capacity_units"]) <= 0
]
print("Count:", len(invalid_capacity))

print("\nInvalid reliability scores:")
invalid_scores = [
    row["supplier_id"] for row in rows
    if not 0 <= float(row["reliability_score"]) <= 100
]
print("Count:", len(invalid_scores))

print("\nDuplicate supplier IDs:")
ids = [row["supplier_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\n========== AUDIT COMPLETE ==========")
