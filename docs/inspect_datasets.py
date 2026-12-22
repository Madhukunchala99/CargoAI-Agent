
import csv
from pathlib import Path

data_folder = Path("data/raw")

for file_path in sorted(data_folder.glob("*.csv")):
    print("\n" + "=" * 80)
    print("FILE:", file_path.name)

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

        print("Total records:", len(rows))
        print("Total columns:", len(reader.fieldnames))
        print("Columns:", reader.fieldnames)

        if rows:
            print("First record:", rows[0])
