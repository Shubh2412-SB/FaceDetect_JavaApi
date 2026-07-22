# # 50 img direct captures old but working
# import cv2
# import os
# import sys   # <-- Added to receive arguments from Java

# # -------------------------------
# # Get User ID from Java argument
# # -------------------------------

# # If ID is passed from Java: python capture_dataset.py 2
# if len(sys.argv) > 1:
#     face_id = sys.argv[1]          # Receive ID from Java
# else:
#     face_id = input("Enter User ID: ")   # Fallback manual input

# print("User ID Received:", face_id, flush=True)   # flush=True ensures Java receives output

# # -------------------------------
# # Start Camera
# # -------------------------------

# cam = cv2.VideoCapture(0)

# # Load Haar Cascade face detector
# cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
# detector = cv2.CascadeClassifier(cascade_path)

# # Check cascade loaded properly
# if detector.empty():
#     print("❌ Error loading Haar Cascade", flush=True)
#     exit()

# count = 0

# # -------------------------------
# # Capture Loop
# # -------------------------------

# while True:
#     ret, img = cam.read()

#     if not ret:
#         break

#     # Convert frame to grayscale
#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#     # Detect faces
#     faces = detector.detectMultiScale(gray, 1.3, 5)

#     for (x, y, w, h) in faces:
#         count += 1

#         # Draw rectangle around face
#         cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)

#         # Save cropped face image
#         cv2.imwrite(
#             f"dataset/User.{face_id}.{count}.jpg",
#             gray[y:y+h, x:x+w]
#         )

#         # Show live camera window
#         cv2.imshow("Face Capture", img)

#     # ESC key OR 50 images reached → STOP
#     if cv2.waitKey(1) == 27 or count >= 50:
#         break

# # -------------------------------
# # Release Resources
# # -------------------------------

# cam.release()
# cv2.destroyAllWindows()

# print("Dataset generation completed", flush=True)
import cv2
import os
import sys

# -------------------------------
# Get User ID from Java argument
# -------------------------------

if len(sys.argv) > 1:
    face_id = sys.argv[1]
else:
    face_id = input("Enter User ID: ")

print("User ID Received:", face_id, flush=True)

# -------------------------------
# Create Dataset Folder If Missing
# -------------------------------

dataset_path = r"E:\Projects\FaceDetect_JavaApi\dataset"
os.makedirs(dataset_path, exist_ok=True)

# -------------------------------
# Start Camera
# -------------------------------

cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Camera not accessible", flush=True)
    exit()

# -------------------------------
# Load Haar Cascade
# -------------------------------

cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
detector = cv2.CascadeClassifier(cascade_path)

if detector.empty():
    print("Haar Cascade NOT loaded", flush=True)
    exit()

print("Camera started successfully", flush=True)

count = 0
max_images = 50

# -------------------------------
# Capture Loop
# -------------------------------

while True:

    ret, img = cam.read()

    if not ret:
        print("Frame capture failed", flush=True)
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = detector.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    for (x, y, w, h) in faces:

        count += 1

        face_img = gray[y:y+h, x:x+w]

        file_path = os.path.join(dataset_path, f"User.{face_id}.{count}.jpg")

        cv2.imwrite(file_path, face_img)

        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

        cv2.imshow("Face Capture", img)

        print("Saved:", file_path, flush=True)

    if cv2.waitKey(1) == 27 or count >= max_images:
        break

# -------------------------------
# Cleanup
# -------------------------------

cam.release()
cv2.destroyAllWindows()

print("Dataset generation completed", flush=True)
print("Total images captured:", count, flush=True)
