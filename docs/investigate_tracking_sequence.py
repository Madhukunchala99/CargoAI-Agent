
import csv
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

with open(DATA_DIR / "02_tracking_events.csv", encoding="utf-8-sig", newline="") as file:
    tracking = list(csv.DictReader(file))

shipment_events = defaultdict(list)

for event in tracking:
    timestamp = datetime.fromisoformat(
        event["event_timestamp_utc"].replace("Z", "+00:00")
    )
    shipment_events[event["shipment_id"]].append((timestamp, event))

duplicate_signatures = Counter()
same_timestamp_groups = 0

for shipment_id, events in shipment_events.items():
    events.sort(key=lambda item: item[0])

    for timestamp, event in events:
        signature = (
            shipment_id,
            event["event_timestamp_utc"],
            event["event_type"],
            event["status"]
        )
        duplicate_signatures[signature] += 1

    timestamps = Counter(timestamp for timestamp, event in events)
    same_timestamp_groups += sum(1 for count in timestamps.values() if count > 1)

duplicate_groups = {
    signature: count
    for signature, count in duplicate_signatures.items()
    if count > 1
}

print("========== SORTED TRACKING INVESTIGATION ==========")

print("Shipments investigated:", len(shipment_events))
print("Duplicate observation groups:", len(duplicate_groups))
print("Repeated records:", sum(count - 1 for count in duplicate_groups.values()))
print("Shipments with multiple events at identical timestamps:", sum(
    1 for events in shipment_events.values()
    if len({timestamp for timestamp, event in events}) < len(events)
))

print("\nChronological event sequence for first 3 shipments:")

for shipment_id in sorted(shipment_events)[:3]:
    print("\nShipment:", shipment_id)

    for timestamp, event in shipment_events[shipment_id]:
        print(timestamp.isoformat(), "|", event["event_type"], "|", event["status"])

print("\n========== INVESTIGATION COMPLETE ==========")
