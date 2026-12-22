
import csv
from collections import Counter
from datetime import date

FILE = "data/raw/14_knowledge_base_index.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== KNOWLEDGE BASE INDEX AUDIT ==========")

print("Total documents:", len(rows))

print("\nDocument type distribution:")
print(Counter(row["document_type"] for row in rows))

print("\nSource distribution:")
print(Counter(row["source_label"] for row in rows))

print("\nVersion distribution:")
print(Counter(row["version"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    print(column, ":", count)

print("\nDuplicate document IDs:")
ids = [row["document_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\nDuplicate filenames:")
files = [row["file_name"] for row in rows]
print(len(files) - len(set(files)))

print("\nInvalid date ranges:")
invalid_dates = []

for row in rows:
    try:
        effective = date.fromisoformat(row["effective_date"])
        expiry = date.fromisoformat(row["expiry_date"])

        if expiry < effective:
            invalid_dates.append(row["document_id"])

    except ValueError:
        invalid_dates.append(row["document_id"])

print("Count:", len(invalid_dates))
print("Examples:", invalid_dates[:10])

print("\n========== AUDIT COMPLETE ==========")
