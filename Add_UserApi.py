import csv
import os
import sys

# -----------------------------
# Absolute File Path
# -----------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE_DIR, "people.csv")

print("CSV PATH =>", FILE, flush=True)

# -----------------------------
# Validate Arguments
# -----------------------------

if len(sys.argv) < 3:
    print("ERROR: Missing arguments", flush=True)
    sys.exit(1)

person_id = sys.argv[1].strip()
name = " ".join(sys.argv[2:]).strip()

print("RECEIVED ID =>", person_id, flush=True)
print("RECEIVED NAME =>", name, flush=True)

if person_id == "" or name == "":
    print("ERROR: Empty ID or Name", flush=True)
    sys.exit(1)

# -----------------------------
# Create CSV If Missing
# -----------------------------

if not os.path.exists(FILE):
    print("CSV FILE NOT FOUND. CREATING NEW FILE", flush=True)

    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name"])

# -----------------------------
# Duplicate Check
# -----------------------------

with open(FILE, "r", newline="", encoding="utf-8") as f:

    reader = csv.DictReader(f)

    for row in reader:
        if row["ID"] == person_id:
            print("ERROR: USER_ID_ALREADY_EXISTS", flush=True)
            sys.exit(1)

# -----------------------------
# Append User
# -----------------------------

with open(FILE, "a", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)
    writer.writerow([person_id, name])

print("SUCCESS: USER ADDED TO CSV", flush=True)
print("REGISTERED " + person_id + " " + name, flush=True)



# import csv
# import os
# import sys

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# FILE = os.path.join(BASE_DIR, "people.csv")

# # -----------------------------
# # Validate Arguments
# # -----------------------------

# if len(sys.argv) < 3:
#     print("ERROR: Missing arguments. Usage: python Add_UserApi.py <id> <name>", flush=True)
#     sys.exit(1)

# person_id = sys.argv[1].strip()
# name = " ".join(sys.argv[2:]).strip()   # Allows FULL NAME WITH SPACE

# if person_id == "" or name == "":
#     print("ERROR: ID or Name cannot be empty", flush=True)
#     sys.exit(1)

# # -----------------------------
# # Create File If Not Exists
# # -----------------------------

# if not os.path.exists(FILE):
#     with open(FILE, "w", newline="", encoding="utf-8") as f:
#         writer = csv.writer(f)
#         writer.writerow(["ID", "Name"])

# # -----------------------------
# # Duplicate Check
# # -----------------------------

# with open(FILE, "r", newline="", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         if row["ID"] == person_id:
#             print("ERROR: USER_ID_ALREADY_EXISTS", flush=True)
#             sys.exit(1)

# # -----------------------------
# # Write User
# # -----------------------------

# with open(FILE, "a", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow([person_id, name])

# print("REGISTERED " + person_id + " " + name, flush=True)



# import csv
# import os
# import sys

# FILE = "people.csv"

# # -----------------------------
# # Validate Arguments From Java
# # -----------------------------

# if len(sys.argv) < 3:
#     print("ERROR: Missing arguments. Usage: python Add_UserApi.py <id> <name>", flush=True)
#     sys.exit(1)

# person_id = sys.argv[1].strip()
# name = sys.argv[2].strip()

# if person_id == "" or name == "":
#     print("ERROR: ID or Name cannot be empty", flush=True)
#     sys.exit(1)

# # -----------------------------
# # Check Duplicate ID
# # -----------------------------

# if os.path.exists(FILE):

#     with open(FILE, "r", newline="", encoding="utf-8") as f:
#         reader = csv.DictReader(f)

#         for row in reader:
#             if row["ID"] == person_id:
#                 print("ERROR: USER_ID_ALREADY_EXISTS", flush=True)
#                 sys.exit(1)

# # -----------------------------
# # Write To CSV
# # -----------------------------

# file_exists = os.path.isfile(FILE)

# with open(FILE, "a", newline="", encoding="utf-8") as f:

#     writer = csv.writer(f)

#     # Write header only once
#     if not file_exists:
#         writer.writerow(["ID", "Name"])

#     writer.writerow([person_id, name])

# # -----------------------------
# # Success Output For Java
# # -----------------------------

# print("REGISTERED " + person_id + " " + name, flush=True)

# start old
# import csv
# import os

# FILE = "people.csv"


# def get_next_id():
#     if not os.path.exists(FILE):
#         return 1

#     with open(FILE, "r") as f:
#         reader = csv.DictReader(f)
#         ids = [int(row["ID"]) for row in reader]

#     return max(ids) + 1 if ids else 1


# def id_exists(pid):
#     if not os.path.exists(FILE):
#         return False

#     with open(FILE, "r") as f:
#         reader = csv.DictReader(f)
#         for row in reader:
#             if row["ID"] == str(pid):
#                 return True
#     return False


# print("\n==== FACE DATA ENTRY MENU ====\n")
# print("1. Auto Generate ID")
# print("2. Manual ID Entry\n")

# choice = input("Select Option (1/2): ")

# if choice == "1":
#     person_id = get_next_id()
#     print("Generated ID:", person_id)
# else:
#     person_id = input("Enter Person ID: ")

#     if id_exists(person_id):
#         print("ERROR: ID Already Exists!")
#         exit()


# name = input("Enter Person Name: ").strip()

# if name == "":
#     print("Name cannot be empty!")
#     exit()

# file_exists = os.path.isfile(FILE)

# with open(FILE, "a", newline="") as f:
#     writer = csv.writer(f)

#     if not file_exists:
#         writer.writerow(["ID", "Name"])

#     writer.writerow([person_id, name])

# print("\nSUCCESS: Person Added Successfully!")
# import csv
# import os
# import sys

# FILE = "people.csv"

# if len(sys.argv) < 3:
#     print("Missing arguments")
#     exit()

# person_id = sys.argv[1]
# name = sys.argv[2]

# file_exists = os.path.isfile(FILE)

# with open(FILE, "a", newline="") as f:
#     writer = csv.writer(f)

#     if not file_exists:
#         writer.writerow(["ID", "Name"])

#     writer.writerow([person_id, name])

# print("User Registered Successfully")
