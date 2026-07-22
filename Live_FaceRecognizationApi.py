import cv2
import csv
import os

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read('trainer/trainer.yml')

cascadePath = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
faceCascade = cv2.CascadeClassifier(cascadePath)

if faceCascade.empty():
    print(" Haar Cascade NOT Loaded")
    exit()
    # ❌
else:
    print(" Haar Cascade Loaded Successfully")
    # ✅

font = cv2.FONT_HERSHEY_SIMPLEX

names = {}

with open("people.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        names[int(row["ID"])] = row["Name"]

cam = cv2.VideoCapture(0)

while True:
    ret, img = cam.read()

    if not ret:
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = faceCascade.detectMultiScale(gray, 1.2, 5)

    for (x, y, w, h) in faces:

        id, confidence = recognizer.predict(gray[y:y+h, x:x+w])

        if confidence < 60:
            name = names.get(id, "Unknown")
        else:
            name = "Unknown"

        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(img, name, (x+5, y-5), font, 1, (255, 255, 255), 2)

    cv2.imshow('Live Face Recognition', img)

    if cv2.waitKey(1) & 0xFF == 27:   # ESC key
        break

cam.release()
cv2.destroyAllWindows()
