from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("login.html")

@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']

    # pass username correctly
    subprocess.run(["python", "proctor.py", username])

    return "Exam Started for " + username

if __name__ == '__main__':
    app.run(debug=True)