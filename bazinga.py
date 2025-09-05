import random

from flask import Flask, render_template, request

app=Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/calcLove", methods = ["POST"])
def calcLove():

    d= request.form
    ime1= d.get("ime1")
    ime2= d.get("ime2")
    if ime1 == "" or ime2 == "":
        rez=f"0%"
    elif ime1 == "Matic" or ime2 == "Matic":
        rez=f"{random.randint(90,100)} %"
    elif ime1 == "Maks" or ime2 == "Maks":
        rez=f"{random.randint(0,5)} %"
    else:
        rez = f"{ime1} + {ime2} = {random.randint(0,100)} %"
    

    return render_template("index.html", rezultat = rez)

app.run(debug = True)

