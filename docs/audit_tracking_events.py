
import csv
from pathlib import Path
from datetime import datetime
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

def load_csv(filename):
    with open(DATA_DIR / filename, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

tracking = load_csv("02_tracking_events.csv")
shipments = load_csv("01_shipment_master.csv")

valid_shipment_ids = {row["shipment_id"] for row in shipments}

missing_shipment = []
invalid_shipment = []
missing_timestamp = []
invalid_timestamp = []
missing_event_type = []
missing_status = []

for event in tracking:
    event_id = event["tracking_event_id"]
    shipment_id = event["shipment_id"]
    timestamp = event["event_timestamp_utc"]

    if not shipment_id:
        missing_shipment.append(event_id)
    elif shipment_id not in valid_shipment_ids:
        invalid_shipment.append(event_id)

    if not timestamp:
        missing_timestamp.append(event_id)
    else:
        try:
            datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        except ValueError:
            invalid_timestamp.append(event_id)

    if not event["event_type"]:
        missing_event_type.append(event_id)

    if not event["status"]:
        missing_status.append(event_id)

print("========== TRACKING EVENT AUDIT ==========")
print("Total tracking events:", len(tracking))
print("Missing shipment IDs:", len(missing_shipment))
print("Invalid shipment references:", len(invalid_shipment))
print("Missing timestamps:", len(missing_timestamp))
print("Invalid timestamps:", len(invalid_timestamp))
print("Missing event types:", len(missing_event_type))
print("Missing statuses:", len(missing_status))

print("\nEvent type distribution:")
print(Counter(event["event_type"] for event in tracking))

print("\nData quality status distribution:")
print(Counter(event["data_quality_status"] for event in tracking))

print("\nSource timezone distribution:")
print(Counter(event["source_timezone"] for event in tracking))

print("\n========== AUDIT COMPLETE ==========")
