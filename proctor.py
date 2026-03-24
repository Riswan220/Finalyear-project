import cv2
import time
import os
import sys
from report import generate_report

# get student name
student_name = sys.argv[1] if len(sys.argv) > 1 else "Student"

# create evidence folder
if not os.path.exists("evidence"):
    os.makedirs("evidence")

face_cascade = cv2.CascadeClassifier(
cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

cap = cv2.VideoCapture(0)

warning_count = 0

# 2 hours
exam_duration = 7200
start_time = time.time()

while True:

    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray,1.3,5)

    if len(faces) == 0:

        cv2.putText(frame,"No Face",(20,40),
        cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

        warning_count += 1
        cv2.imwrite(f"evidence/warning_{warning_count}.jpg", frame)

    elif len(faces) > 1:

        cv2.putText(frame,"Multiple Persons",(20,40),
        cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

        warning_count += 1
        cv2.imwrite(f"evidence/warning_{warning_count}.jpg", frame)

    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)

    elapsed = int(time.time() - start_time)
    remaining = exam_duration - elapsed

    cv2.putText(frame,f"Name: {student_name}",(20,80),
    cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,255),2)

    cv2.putText(frame,f"Warnings: {warning_count}",(20,120),
    cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,255),2)

    cv2.putText(frame,f"Time Left: {remaining}",(20,160),
    cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,0),2)

    if warning_count >= 3:

        cv2.putText(frame,"Exam Terminated",(20,200),
        cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

        cv2.imshow("Proctoring", frame)
        cv2.waitKey(3000)

        generate_report(student_name, warning_count)
        break

    if remaining <= 0:

        cv2.putText(frame,"Exam Finished",(20,200),
        cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

        cv2.imshow("Proctoring", frame)
        cv2.waitKey(3000)

        generate_report(student_name, warning_count)
        break

    cv2.imshow("Proctoring", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()