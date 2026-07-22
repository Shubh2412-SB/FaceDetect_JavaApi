# # new code starts here dont use emojis ,Symbols etc java does not supports errors may occur
# import sys
# sys.stdout.reconfigure(encoding='utf-8')

# import cv2
# import numpy as np
# from PIL import Image
# import os

# dataset_path = "dataset"

# recognizer = cv2.face.LBPHFaceRecognizer_create()

# cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
# detector = cv2.CascadeClassifier(cascade_path)

# if detector.empty():
#     # print("❌ Haar Cascade NOT loaded")
#     print(" Haar Cascade NOT loaded")
#     exit()
# else:
#     # print("✅ Haar Cascade loaded successfully")
#      print(" Haar Cascade loaded successfully")

# def getImagesAndLabels(path):

#     image_paths = [os.path.join(path, f) for f in os.listdir(path)]

#     face_samples = []
#     ids = []

#     for image_path in image_paths:

#         gray_img = Image.open(image_path).convert('L')
#         img_numpy = np.array(gray_img, 'uint8')

#         id = int(os.path.split(image_path)[-1].split(".")[1])

#         faces = detector.detectMultiScale(img_numpy)

#         for (x, y, w, h) in faces:
#             face_samples.append(img_numpy[y:y+h, x:x+w])
#             ids.append(id)

#     return face_samples, ids


# print("Training faces...")

# faces, ids = getImagesAndLabels(dataset_path)

# recognizer.train(faces, np.array(ids))

# os.makedirs("trainer", exist_ok=True)

# recognizer.write("trainer/trainer.yml")

# # print("✅ Training Completed Successfully!")
# print(" Training Completed Successfully!")

import sys
sys.stdout.reconfigure(encoding='utf-8')

import cv2
import numpy as np
from PIL import Image
import os

# ---------------- CONFIG ----------------

dataset_path = r"E:\Projects\FaceDetect_JavaApi\dataset"
trainer_path = r"E:\Projects\FaceDetect_JavaApi\trainer"

# ----------------------------------------

recognizer = cv2.face.LBPHFaceRecognizer_create()

cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
detector = cv2.CascadeClassifier(cascade_path)

if detector.empty():
    print(" Haar Cascade NOT loaded")
    exit()
else:
    print(" Haar Cascade loaded successfully")

# -------- Dataset Check --------

if not os.path.exists(dataset_path):
    print(" Dataset folder not found")
    print(" Path:", dataset_path)
    exit()

# ---------------- Function ----------------

def getImagesAndLabels(path):

    image_paths = [os.path.join(path, f) for f in os.listdir(path)]

    face_samples = []
    ids = []

    for image_path in image_paths:

        if not image_path.lower().endswith((".jpg", ".png", ".jpeg")):
            continue

        gray_img = Image.open(image_path).convert('L')
        img_numpy = np.array(gray_img, 'uint8')

        try:
            id = int(os.path.split(image_path)[-1].split(".")[1])
        except:
            print(" Invalid filename format:", image_path)
            continue

        faces = detector.detectMultiScale(img_numpy, scaleFactor=1.2, minNeighbors=5)

        for (x, y, w, h) in faces:
            face_samples.append(img_numpy[y:y+h, x:x+w])
            ids.append(id)

    return face_samples, ids

# ---------------- Training ----------------

print(" Training faces...")

faces, ids = getImagesAndLabels(dataset_path)

if len(faces) == 0:
    print(" No faces found in dataset")
    exit()

recognizer.train(faces, np.array(ids))

os.makedirs(trainer_path, exist_ok=True)

recognizer.write(os.path.join(trainer_path, "trainer.yml"))

print(" Training Completed Successfully!")
# print(" Trainer file saved in:", trainer_path)//output :PYTHON:  Trainer file saved in: E:\Projects\FaceDetect_JavaApi\trainer
