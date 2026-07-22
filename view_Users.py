import csv
import os

FILE = "people.csv"

if not os.path.exists(FILE):
    print("No Data Found")
    exit()

with open(FILE) as f:
    reader = csv.DictReader(f)

    print("\nREGISTERED PEOPLE\n")

    for row in reader:
        print("ID:", row["ID"], " Name:", row["Name"])