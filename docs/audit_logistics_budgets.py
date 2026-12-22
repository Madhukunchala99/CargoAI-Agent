
import csv
from collections import Counter

FILE = "data/raw/13_logistics_budgets.csv"

with open(FILE, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("========== LOGISTICS BUDGET AUDIT ==========")

print("Total budget records:", len(rows))

print("\nHub distribution:")
print(Counter(row["hub_id"] for row in rows))

print("\nPlanning period distribution:")
print(Counter(row["planning_period"] for row in rows))

print("\nCurrency distribution:")
print(Counter(row["currency"] for row in rows))

print("\nMissing values:")
for column in rows[0]:
    count = sum(not row[column].strip() for row in rows)
    if count:
        print(column, ":", count)

print("\nBudget calculation mismatches:")
mismatches = []

for row in rows:
    expected = (
        float(row["allocated_budget_inr"])
        - float(row["actual_expenditure_inr"])
        - float(row["committed_costs_inr"])
    )

    actual = float(row["available_budget_inr"])

    if abs(expected - actual) > 0.01:
        mismatches.append(row["budget_id"])

print("Count:", len(mismatches))
print("Examples:", mismatches[:10])

print("\nInvalid negative budget values:")
cost_columns = [
    "allocated_budget_inr",
    "actual_expenditure_inr",
    "committed_costs_inr"
]

invalid = []

for row in rows:
    for column in cost_columns:
        if float(row[column]) < 0:
            invalid.append((row["budget_id"], column))

print("Count:", len(invalid))
print("Examples:", invalid[:10])

print("\nDuplicate budget IDs:")
ids = [row["budget_id"] for row in rows]
print(len(ids) - len(set(ids)))

print("\n========== AUDIT COMPLETE ==========")
