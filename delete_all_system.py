import os
import shutil

DATASET_PATH = "dataset"
TRAINER_PATH = "trainer"
CSV_FILE = "people.csv"

print("STARTING FULL SYSTEM RESET...")

# -------------------------
# DELETE DATASET
# -------------------------

if os.path.exists(DATASET_PATH):
    shutil.rmtree(DATASET_PATH)
    print("Dataset Folder Deleted")

os.makedirs(DATASET_PATH, exist_ok=True)
print("New Dataset Folder Created")

# -------------------------
# DELETE TRAINER
# -------------------------

if os.path.exists(TRAINER_PATH):
    shutil.rmtree(TRAINER_PATH)
    print("Trainer Folder Deleted")

os.makedirs(TRAINER_PATH, exist_ok=True)
print("New Trainer Folder Created")

# -------------------------
# DELETE CSV
# -------------------------

if os.path.exists(CSV_FILE):
    os.remove(CSV_FILE)
    print("people.csv Deleted")
else:
    print("people.csv Not Found")

# -------------------------
# RECREATE CSV HEADER
# -------------------------

with open(CSV_FILE, "w") as f:
    f.write("ID,Name\n")

print("people.csv Recreated")

print("SYSTEM FULL-RESET DONE SUCCESSFULLY")


#this code manually deleted all system data for a face recognition system ask code YES
#  import os
# import shutil

# DATASET_PATH = "dataset"
# TRAINER_PATH = "trainer"
# CSV_FILE = "people.csv"

# print("\n⚠ WARNING: FULL FACE SYSTEM RESET")
# confirm = input("Type YES to continue: ")

# if confirm != "YES":
#     print("Reset Cancelled")
#     exit()

# # -------------------------
# # DELETE DATASET
# # -------------------------

# if os.path.exists(DATASET_PATH):
#     shutil.rmtree(DATASET_PATH)
#     print("Dataset Folder Deleted")

# os.makedirs(DATASET_PATH)
# print("New Dataset Folder Created")

# # -------------------------
# # DELETE TRAINER
# # -------------------------

# if os.path.exists(TRAINER_PATH):
#     shutil.rmtree(TRAINER_PATH)
#     print("Trainer Folder Deleted")

# os.makedirs(TRAINER_PATH)
# print("New Trainer Folder Created")

# # -------------------------
# # DELETE CSV
# # -------------------------

# if os.path.exists(CSV_FILE):
#     os.remove(CSV_FILE)
#     print("people.csv Deleted")

# print("\nSYSTEM RESET DONE SUCCESSFULLY ✅")
