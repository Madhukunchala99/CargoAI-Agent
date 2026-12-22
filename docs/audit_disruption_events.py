
import csv
from collections import Counter
from datetime import datetime

FILE = "data/raw/05_disruption_weather_events.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== DISRUPTION AUDIT ==========")

print("Total disruption records:", len(rows))

print("\nEvent type distribution:")
print(Counter(row["event_type"] for row in rows))

print("\nSeverity distribution:")
print(Counter(row["severity"] for row in rows))

print("\nSource distribution:")
print(Counter(row["source_name"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    if count:
        print(column, ":", count)

print("\nInvalid date ranges:")
invalid_dates = []

for row in rows:
    start = datetime.fromisoformat(row["start_time_utc"].replace("Z", "+00:00"))
    end = datetime.fromisoformat(row["end_time_utc"].replace("Z", "+00:00"))

    if end <= start:
        invalid_dates.append(row["event_id"])

print("Count:", len(invalid_dates))
print("Examples:", invalid_dates[:10])

print("\nDuplicate event IDs:")
ids = [row["event_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\n========== AUDIT COMPLETE ==========")
