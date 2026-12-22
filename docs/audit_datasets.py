
import csv
from pathlib import Path
from collections import Counter

DATA = Path("data/raw")

def load_csv(filename):
    with open(DATA / filename, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

files = {
    "shipments": "01_shipment_master.csv",
    "tracking": "02_tracking_events.csv",
    "carriers": "03_carrier_records.csv",
    "lanes": "04_lane_port_records.csv",
    "disruptions": "05_disruption_weather_events.csv",
    "orders": "06_customer_orders_sla.csv",
    "purchase_orders": "07_purchase_orders.csv",
    "suppliers": "08_supplier_records.csv",
    "skus": "09_sku_master.csv",
    "inventory": "10_inventory_records.csv",
    "customs": "11_customs_compliance_records.csv",
    "freight": "12_freight_rate_cost_records.csv",
    "budgets": "13_logistics_budgets.csv",
}

data = {name: load_csv(filename) for name, filename in files.items()}

print("\n========== DUPLICATE ID CHECK ==========")

id_columns = {
    "shipments": "shipment_id",
    "tracking": "tracking_event_id",
    "carriers": "carrier_id",
    "lanes": "lane_id",
    "disruptions": "event_id",
    "orders": "order_id",
    "purchase_orders": "po_id",
    "suppliers": "supplier_id",
    "skus": "sku_id",
    "inventory": "inventory_record_id",
    "customs": "customs_record_id",
    "freight": "freight_rate_id",
    "budgets": "budget_id",
}

for name, column in id_columns.items():
    values = [r[column] for r in data[name]]
    duplicates = [k for k, v in Counter(values).items() if v > 1]
    print(f"{name}: {len(duplicates)} duplicate IDs")

print("\n========== MISSING VALUE CHECK ==========")

for name, rows in data.items():
    missing = {}
    for column in rows[0]:
        count = sum(
            1 for row in rows
            if row[column] is None or not row[column].strip()
        )
        if count:
            missing[column] = count
    print(f"\n{name}: {missing if missing else 'No missing values'}")

print("\n========== FOREIGN KEY CHECK ==========")

def check_reference(label, source, source_column, target, target_column):
    valid_ids = {r[target_column] for r in data[target]}
    invalid = sorted({
        r[source_column] for r in data[source]
        if r[source_column] and r[source_column] not in valid_ids
    })
    print(f"{label}: {len(invalid)} invalid references")
    if invalid:
        print("Examples:", invalid[:10])

checks = [
    ("Shipment -> Carrier", "shipments", "carrier_id", "carriers", "carrier_id"),
    ("Shipment -> Lane", "shipments", "lane_id", "lanes", "lane_id"),
    ("Shipment -> SKU", "shipments", "sku_id", "skus", "sku_id"),
    ("Tracking -> Shipment", "tracking", "shipment_id", "shipments", "shipment_id"),
    ("Orders -> Shipment", "orders", "shipment_id", "shipments", "shipment_id"),
    ("Orders -> SKU", "orders", "sku_id", "skus", "sku_id"),
    ("Purchase Orders -> Supplier", "purchase_orders", "supplier_id", "suppliers", "supplier_id"),
    ("Purchase Orders -> SKU", "purchase_orders", "sku_id", "skus", "sku_id"),
    ("Inventory -> SKU", "inventory", "sku_id", "skus", "sku_id"),
    ("Customs -> Shipment", "customs", "shipment_id", "shipments", "shipment_id"),
    ("Freight -> Carrier", "freight", "carrier_id", "carriers", "carrier_id"),
    ("Freight -> Lane", "freight", "lane_id", "lanes", "lane_id"),
    ("Disruption -> Lane", "disruptions", "affected_lane_id", "lanes", "lane_id"),
]

for check in checks:
    check_reference(*check)

print("\n========== MODE CONSISTENCY CHECK ==========")

carrier_map = {r["carrier_id"]: r for r in data["carriers"]}
lane_map = {r["lane_id"]: r for r in data["lanes"]}

carrier_mismatches = 0
lane_mismatches = 0

for shipment in data["shipments"]:
    carrier = carrier_map.get(shipment["carrier_id"])
    lane = lane_map.get(shipment["lane_id"])

    if carrier:
        modes = [m.strip().lower() for m in carrier["modes_served"].split(",")]
        if shipment["mode"].lower() not in modes:
            carrier_mismatches += 1

    if lane and shipment["mode"].lower() != lane["mode"].lower():
        lane_mismatches += 1

print("Shipment/carrier mode mismatches:", carrier_mismatches)
print("Shipment/lane mode mismatches:", lane_mismatches)

print("\n========== SUPPLIER SKU CHECK ==========")

known_skus = {r["sku_id"] for r in data["skus"]}
invalid_supplier_skus = set()

for supplier in data["suppliers"]:
    supplied = supplier["supplied_sku_ids"].split(";")
    for sku in supplied:
        sku = sku.strip()
        if sku and sku not in known_skus:
            invalid_supplier_skus.add(sku)

print("Invalid supplier SKU references:", len(invalid_supplier_skus))
if invalid_supplier_skus:
    print("Examples:", sorted(invalid_supplier_skus)[:10])

print("\n========== HUB ID CHECK ==========")

valid_hubs = {"HUB_W", "HUB_S", "HUB_N"}

for name, columns in {
    "shipments": ["origin_hub_id", "destination_hub_id"],
    "purchase_orders": ["hub_id"],
    "inventory": ["hub_id"],
    "budgets": ["hub_id"],
}.items():
    invalid = {
        row[column]
        for row in data[name]
        for column in columns
        if row[column] and row[column] not in valid_hubs
    }
    print(f"{name}: {len(invalid)} invalid hub references", sorted(invalid)[:10])

print("\n========== AUDIT COMPLETE ==========")
