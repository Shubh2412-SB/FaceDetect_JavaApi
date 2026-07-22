# import csv

# FILE = "people.csv"

# pid = input("Enter ID To Update: ")
# new_name = input("Enter New Name: ")

# rows = []
# updated = False

# with open(FILE) as f:
#     reader = csv.DictReader(f)
#     fieldnames = reader.fieldnames

#     for row in reader:
#         if row["ID"] == pid:
#             row["Name"] = new_name
#             updated = True
#         rows.append(row)

# if updated:
#     with open(FILE, "w", newline="") as f:
#         writer = csv.DictWriter(f, fieldnames=fieldnames)
#         writer.writeheader()
#         writer.writerows(rows)

#     print("Updated Successfully")
# else:
#     print("ID Not Found")


# Update_userapi.py

import csv
import sys

FILE = "people.csv"

pid = sys.argv[1]        # ID from Java
new_name = sys.argv[2]  # Name from Java

rows = []
updated = False

with open(FILE) as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames

    for row in reader:
        if row["ID"] == pid:
            row["Name"] = new_name
            updated = True
        rows.append(row)

if updated:
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print("Updated Successfully")
else:
    print("ID Not Found")
