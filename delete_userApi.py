import csv
import os
import sys

DATASET_PATH = "dataset"
CSV_FILE = "people.csv"

# -----------------------------
# GET USER ID FROM COMMAND LINE
# -----------------------------

if len(sys.argv) < 2:
    print("Usage: python delete_userApi.py <USER_ID>")
    sys.exit()

delete_id = sys.argv[1]

print("\nDELETE USER ID:", delete_id)

# -----------------------------
# DELETE FROM CSV
# -----------------------------

if not os.path.exists(CSV_FILE):
    print("people.csv NOT FOUND")
    sys.exit()

rows = []
found = False

with open(CSV_FILE, 'r') as file:
    reader = csv.reader(file)
    header = next(reader)  # skip header

    for row in reader:
        if row[0] != delete_id:
            rows.append(row)
        else:
            found = True

if not found:
    print("User ID not found in CSV")
    sys.exit()

# Write back remaining users
with open(CSV_FILE, 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name"])
    writer.writerows(rows)

print("CSV ENTRY DELETED")

# -----------------------------
# DELETE USER IMAGES
# -----------------------------

if not os.path.exists(DATASET_PATH):
    print("Dataset folder NOT FOUND")
    sys.exit()

deleted_images = 0

for file in os.listdir(DATASET_PATH):

    if file.startswith(f"User.{delete_id}."):
        os.remove(os.path.join(DATASET_PATH, file))
        deleted_images += 1

print("Deleted Images:", deleted_images)

# -----------------------------
# DELETE TRAINER (FORCE RETRAIN)
# -----------------------------

trainer_path = "trainer/trainer.yml"

if os.path.exists(trainer_path):
    os.remove(trainer_path)
    print("Trainer Model Deleted (Retrain Required)")

print("\nUSER DELETED SUCCESSFULLY ✅")




# import csv

# FILE = "people.csv"

# pid = input("Enter ID To Delete: ")

# rows = []
# deleted = False

# with open(FILE) as f:
#     reader = csv.DictReader(f)
#     fieldnames = reader.fieldnames

#     for row in reader:
#         if row["ID"] != pid:
#             rows.append(row)
#         else:
#             deleted = True

# if deleted:
#     with open(FILE, "w", newline="") as f:
#         writer = csv.DictWriter(f, fieldnames=fieldnames)
#         writer.writeheader()
#         writer.writerows(rows)

#     print("Deleted Successfully")
# else:
#     print("ID Not Found")
