import cv2
import csv
import os
import sys

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer/trainer.yml")

cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
faceCascade = cv2.CascadeClassifier(cascade_path)

if faceCascade.empty():
    print("CASCADE_ERROR")
    exit()

names = {}

with open("people.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        names[int(row["ID"])] = row["Name"]

cam = cv2.VideoCapture(0)

matched_id = None
matched_name = None

while True:

    ret, img = cam.read()

    if not ret:
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = faceCascade.detectMultiScale(gray, 1.2, 5)

    for (x, y, w, h) in faces:

        id, confidence = recognizer.predict(gray[y:y+h, x:x+w])

        if confidence < 60:

            matched_id = id
            matched_name = names.get(id, "Unknown")

            cam.release()
            cv2.destroyAllWindows()

            print("MATCHED", matched_id, matched_name)
            sys.stdout.flush()
            exit()

    cv2.imshow("Attendance Camera", img)

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()

print("NOT_MATCHED")
sys.stdout.flush()
