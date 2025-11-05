from flask import Flask, render_template

serv = Flask(__name__)

@serv.route("/")
def get_home():
    return render_template("serv_home.html")

@serv.route("/outra")
def get_outra():
    return render_template("outra.html")