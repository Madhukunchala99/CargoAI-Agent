
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

def load_csv(filename):
    with open(DATA_DIR / filename, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

orders = load_csv("06_customer_orders_sla.csv")
shipments = load_csv("01_shipment_master.csv")

shipment_map = {
    row["shipment_id"]: row
    for row in shipments
}

sku_mismatches = []
missing_shipments = []

for order in orders:
    shipment_id = order["shipment_id"]
    order_sku = order["sku_id"]

    shipment = shipment_map.get(shipment_id)

    if shipment is None:
        missing_shipments.append(order)
    elif shipment["sku_id"] != order_sku:
        sku_mismatches.append({
            "order_id": order["order_id"],
            "shipment_id": shipment_id,
            "order_sku": order_sku,
            "shipment_sku": shipment["sku_id"]
        })

print("========== ORDER-SHIPMENT AUDIT ==========")
print("Total orders:", len(orders))
print("Total shipments:", len(shipments))
print("Missing shipment references:", len(missing_shipments))
print("SKU mismatches:", len(sku_mismatches))

print("\nMismatch examples:")
for item in sku_mismatches[:10]:
    print(item)

print("\n========== AUDIT COMPLETE ==========")
