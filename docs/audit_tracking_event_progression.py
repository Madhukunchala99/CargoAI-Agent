
import csv
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

with open(DATA_DIR / "02_tracking_events.csv", encoding="utf-8-sig", newline="") as file:
    tracking = list(csv.DictReader(file))

stages = {
    "Booking Confirmed": 1,
    "Cargo Received": 2,
    "Departed Origin": 3,
    "Arrived at Transshipment": 4,
    "Departed Transshipment": 5,
    "Customs Review": 6,
    "Arrived Destination": 7,
    "Out for Delivery": 8
}

shipment_events = defaultdict(list)

for event in tracking:
    timestamp = datetime.fromisoformat(
        event["event_timestamp_utc"].replace("Z", "+00:00")
    )
    shipment_events[event["shipment_id"]].append(
        (timestamp, event["event_type"])
    )

regressions = []
unknown_events = []
shipments_with_regressions = 0
regression_counts = Counter()

for shipment_id, events in shipment_events.items():
    events.sort(key=lambda x: x[0])

    previous_stage = None
    shipment_regressions = 0

    for timestamp, event_type in events:
        current_stage = stages.get(event_type)

        if current_stage is None:
            unknown_events.append((shipment_id, event_type))
            continue

        if previous_stage is not None and current_stage < previous_stage:
            shipment_regressions += 1
            regression_counts[
                (previous_stage, current_stage)
            ] += 1

            regressions.append({
                "shipment_id": shipment_id,
                "event": event_type,
                "timestamp": timestamp.isoformat()
            })

        previous_stage = current_stage

    if shipment_regressions > 0:
        shipments_with_regressions += 1

print("========== EVENT PROGRESSION AUDIT ==========")
print("Total shipments:", len(shipment_events))
print("Total backward stage transitions:", len(regressions))
print("Shipments with backward transitions:", shipments_with_regressions)
print("Unknown event types:", len(unknown_events))

print("\nBackward transition examples:")
for item in regressions[:10]:
    print(item)

print("\nMost frequent backward stage transitions:")
for transition, count in regression_counts.most_common(10):
    print(transition, "Count:", count)

print("\n========== AUDIT COMPLETE ==========")
