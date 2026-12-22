
import csv
from pathlib import Path

DATA = Path("data/raw")

def load(filename):
    with open(DATA / filename, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

inventory = load("10_inventory_records.csv")
budgets = load("13_logistics_budgets.csv")

print("========== INVENTORY AUDIT ==========")

inventory_errors = []

for row in inventory:
    on_hand = int(row["on_hand_quantity"])
    reserved = int(row["reserved_quantity"])
    available = int(row["available_quantity"])

    expected = on_hand - reserved

    if available != expected:
        inventory_errors.append(row["inventory_record_id"])

print("Total inventory records:", len(inventory))
print("Available quantity calculation errors:", len(inventory_errors))
print("Examples:", inventory_errors[:10])

negative_stock = [
    row["inventory_record_id"]
    for row in inventory
    if int(row["available_quantity"]) < 0
]

print("Negative available stock records:", len(negative_stock))

print("\n========== BUDGET AUDIT ==========")

budget_errors = []

for row in budgets:
    allocated = float(row["allocated_budget_inr"])
    actual = float(row["actual_expenditure_inr"])
    committed = float(row["committed_costs_inr"])
    available = float(row["available_budget_inr"])

    expected = allocated - actual - committed

    if abs(available - expected) > 0.01:
        budget_errors.append(row["budget_id"])

print("Total budget records:", len(budgets))
print("Budget calculation errors:", len(budget_errors))
print("Examples:", budget_errors[:10])

print("\n========== AUDIT COMPLETE ==========")
