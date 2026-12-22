
import csv
from pathlib import Path
from collections import Counter, defaultdict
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

shipment_status_counts = Counter(
    shipment["current_status"] for shipment in shipments
)

latest_event_counts = Counter(
    event["event_type"] for event in latest_events.values()
)

latest_status_counts = Counter(
    event["status"] for event in latest_events.values()
)

print("========== CURRENT STATUS AUDIT ==========")
print("Total shipments:", len(shipments))
print("Shipments with latest tracking events:", len(latest_events))

print("\nShipment master current_status distribution:")
print(shipment_status_counts)

print("\nLatest tracking event type distribution:")
print(latest_event_counts)

print("\nLatest tracking status distribution:")
print(latest_status_counts)

print("\nFirst 15 shipment comparisons:")

for shipment in shipments[:15]:
    shipment_id = shipment["shipment_id"]
    latest = latest_events.get(shipment_id)

    print({
        "shipment_id": shipment_id,
        "master_status": shipment["current_status"],
        "latest_event": latest["event_type"] if latest else None,
        "latest_event_status": latest["status"] if latest else None,
        "latest_timestamp": latest["timestamp"].isoformat() if latest else None
    })

print("\n========== AUDIT COMPLETE ==========")
