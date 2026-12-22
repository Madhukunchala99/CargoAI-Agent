
import csv
from pathlib import Path
from collections import defaultdict, Counter

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

def load_csv(filename):
    with open(DATA_DIR / filename, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

orders = load_csv("06_customer_orders_sla.csv")
shipments = load_csv("01_shipment_master.csv")

order_quantities = defaultdict(int)

for order in orders:
    order_quantities[order["shipment_id"]] += int(order["quantity"])

differences = []

for shipment in shipments:
    shipment_id = shipment["shipment_id"]
    difference = int(shipment["quantity"]) - order_quantities[shipment_id]
    differences.append(difference)

print("========== QUANTITY DIFFERENCE INVESTIGATION ==========")
print("Difference distribution:", Counter(differences))
print("Minimum difference:", min(differences))
print("Maximum difference:", max(differences))
print("Total extra shipment units:", sum(differences))
print("Shipments with difference of exactly 1:", differences.count(1))
print("Shipments with difference greater than 1:", sum(1 for d in differences if d > 1))
print("Shipments with zero difference:", differences.count(0))
print("Shipments with negative difference:", sum(1 for d in differences if d < 0))
print("========== INVESTIGATION COMPLETE ==========")
