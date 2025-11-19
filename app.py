from flask import Flask, render_template, redirect, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

 @app.route("/about")
def index():
    return render_template("about.html")

    @app.route("/services")
def index():
    return render_template("services.html")

@app.route("/home")
def index():
    return render_template("home.html")