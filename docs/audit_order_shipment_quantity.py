
import csv
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

def load_csv(filename):
    with open(DATA_DIR / filename, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

orders = load_csv("06_customer_orders_sla.csv")
shipments = load_csv("01_shipment_master.csv")

order_quantities = defaultdict(int)

for order in orders:
    order_quantities[order["shipment_id"]] += int(order["quantity"])

equal = []
under = []
over = []

for shipment in shipments:
    shipment_id = shipment["shipment_id"]
    shipment_quantity = int(shipment["quantity"])
    total_order_quantity = order_quantities.get(shipment_id, 0)

    result = {
        "shipment_id": shipment_id,
        "shipment_quantity": shipment_quantity,
        "total_order_quantity": total_order_quantity
    }

    if total_order_quantity == shipment_quantity:
        equal.append(result)
    elif total_order_quantity < shipment_quantity:
        under.append(result)
    else:
        over.append(result)

print("========== ORDER-SHIPMENT QUANTITY AUDIT ==========")
print("Total shipments:", len(shipments))
print("Shipments with matching quantities:", len(equal))
print("Order quantity below shipment quantity:", len(under))
print("Order quantity above shipment quantity:", len(over))

print("\nUnder quantity examples:")
for item in under[:5]:
    print(item)

print("\nOver quantity examples:")
for item in over[:5]:
    print(item)

print("\nShipments without linked orders:", sum(
    1 for shipment in shipments
    if shipment["shipment_id"] not in order_quantities
))

print("\n========== AUDIT COMPLETE ==========")
