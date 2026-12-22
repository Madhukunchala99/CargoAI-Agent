
import csv
from pathlib import Path
from collections import defaultdict, Counter

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

with open(DATA_DIR / "02_tracking_events.csv", encoding="utf-8-sig", newline="") as file:
    tracking = list(csv.DictReader(file))

shipment_event_counts = defaultdict(Counter)
event_status_counts = defaultdict(Counter)

for event in tracking:
    shipment_id = event["shipment_id"]
    event_type = event["event_type"]
    status = event["status"]

    shipment_event_counts[shipment_id][event_type] += 1
    event_status_counts[event_type][status] += 1

print("========== TRACKING DISTRIBUTION INVESTIGATION ==========")

print("\nEvent type distribution per shipment:")
for event_type in sorted(event_status_counts):
    counts = [
        shipment_event_counts[s][event_type]
        for s in shipment_event_counts
    ]

    print(
        event_type,
        "| Minimum:", min(counts),
        "| Maximum:", max(counts),
        "| Average:", round(sum(counts) / len(counts), 2)
    )

print("\nStatus distribution for each event type:")

for event_type, statuses in sorted(event_status_counts.items()):
    print("\n", event_type)
    print(statuses)

print("\nShipments with identical event type distributions:")

patterns = Counter(
    tuple(sorted(counts.items()))
    for counts in shipment_event_counts.values()
)

print("Unique distribution patterns:", len(patterns))
print("Most common pattern frequency:", patterns.most_common(1)[0][1])

print("\n========== INVESTIGATION COMPLETE ==========")
