import os

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/destination")
def destination():
    return render_template("destination.html")

@app.route("/details")
def details():
    return render_template("details.html")

@app.route("/days")
def days():
    return render_template("days.html")

@app.route("/booking")
def booking():
    return render_template("booking.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port,debug=True)