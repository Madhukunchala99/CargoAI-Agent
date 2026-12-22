
import csv

file_path = "data/raw/05_disruption_weather_events.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    print("COLUMNS:")
    print(reader.fieldnames)

    print("\nFIRST 3 RECORDS:")
    for i, row in enumerate(reader):
        if i == 3:
            break
        print(row)
