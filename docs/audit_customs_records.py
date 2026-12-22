
import csv
from collections import Counter
from datetime import datetime

FILE = "data/raw/11_customs_compliance_records.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== CUSTOMS AUDIT ==========")

print("Total records:", len(rows))

print("\nDocument status distribution:")
print(Counter(row["document_status"] for row in rows))

print("\nClearance stage distribution:")
print(Counter(row["clearance_stage"] for row in rows))

print("\nHold reason distribution:")
print(Counter(row["hold_reason"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    if count:
        print(column, ":", count)

print("\nInvalid timestamps:")
invalid_dates = []

for row in rows:
    try:
        datetime.fromisoformat(
            row["last_updated_utc"].replace("Z", "+00:00")
        )
    except ValueError:
        invalid_dates.append(row["customs_record_id"])

print("Count:", len(invalid_dates))
print("Examples:", invalid_dates[:10])

print("\nDuplicate customs record IDs:")
ids = [row["customs_record_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\n========== AUDIT COMPLETE ==========")
