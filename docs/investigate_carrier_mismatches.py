
import csv
from pathlib import Path
from collections import Counter

DATA = Path("data/raw")

def load(filename):
    with open(DATA / filename, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

shipments = load("01_shipment_master.csv")
carriers = load("03_carrier_records.csv")

carrier_map = {c["carrier_id"]: c for c in carriers}

mismatches = []

for shipment in shipments:
    carrier = carrier_map.get(shipment["carrier_id"])

    if not carrier:
        continue

    supported_modes = [
        mode.strip().lower()
        for mode in carrier["modes_served"].split(",")
    ]

    shipment_mode = shipment["mode"].strip().lower()

    if shipment_mode not in supported_modes:
        mismatches.append({
            "shipment_id": shipment["shipment_id"],
            "carrier_id": shipment["carrier_id"],
            "carrier_name": carrier["carrier_name"],
            "shipment_mode": shipment["mode"],
            "carrier_modes": carrier["modes_served"]
        })

print("Total mismatches:", len(mismatches))

print("\nMismatch count by shipment mode:")
print(Counter(m["shipment_mode"] for m in mismatches))

print("\nMismatch count by carrier:")
print(Counter(m["carrier_id"] for m in mismatches))

print("\nFirst 20 mismatched records:")

for item in mismatches[:20]:
    print(item)
