from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
import datetime

def generate_report(student_name, warnings):

    c = canvas.Canvas("exam_report.pdf", pagesize=letter)

    c.setFont("Helvetica", 14)
    c.drawString(200,750,"AI Proctoring Exam Report")

    c.setFont("Helvetica", 12)
    c.drawString(50,700,"Student Name : " + student_name)

    now = datetime.datetime.now()
    c.drawString(50,670,"Date : " + str(now))

    c.drawString(50,640,"Total Warnings : " + str(warnings))

    c.drawString(50,600,"Evidence Images:")

    y = 560

    if os.path.exists("evidence"):
        for file in os.listdir("evidence"):
            c.drawString(70,y,file)
            y -= 20

    c.save()

    print("Report Generated")