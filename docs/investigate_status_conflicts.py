
import csv
from pathlib import Path
from collections import Counter
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

def load_csv(filename):
    with open(DATA_DIR / filename, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

tracking = load_csv("02_tracking_events.csv")
shipments = load_csv("01_shipment_master.csv")

latest_events = {}

for event in tracking:
    shipment_id = event["shipment_id"]
    timestamp = datetime.fromisoformat(
        event["event_timestamp_utc"].replace("Z", "+00:00")
    )

    if (
        shipment_id not in latest_events
        or timestamp > latest_events[shipment_id]["timestamp"]
    ):
        latest_events[shipment_id] = {
            "timestamp": timestamp,
            "event_type": event["event_type"],
            "status": event["status"]
        }

matrix = Counter()

for shipment in shipments:
    shipment_id = shipment["shipment_id"]
    master_status = shipment["current_status"]
    latest = latest_events[shipment_id]

    matrix[
        (master_status, latest["event_type"], latest["status"])
    ] += 1

print("========== STATUS CONFLICT INVESTIGATION ==========")
print("Unique status combinations:", len(matrix))

print("\nComplete status combination distribution:")

for combination, count in sorted(matrix.items()):
    print(combination, "| Count:", count)

print("\nMaster status vs latest event type:")

event_matrix = Counter()

for (master_status, event_type, event_status), count in matrix.items():
    event_matrix[(master_status, event_type)] += count

for combination, count in sorted(event_matrix.items()):
    print(combination, "| Count:", count)

print("\n========== INVESTIGATION COMPLETE ==========")
