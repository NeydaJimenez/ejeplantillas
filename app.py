from flask import Flask, render_template

app = Flask(__name__)
@app.route("/")
def index():
    arr = ["Joce", "Bri", "Ale"]
    autor = "Neyda Nahomi Jimenez Martinez"
    return render_template("index.html", nombre = autor, amigos = arr)

@app.route("/Edad/")
def index():
    edad = ["16"]
    return render_template("index.html", edad = edad)

@app.route("/Hobby/")
def index():
    hobby = ["Escuchar musica"]
    return render_template("index.html", hobby = hobby)

@app.route("/Comida/")
def index():
    comida = ["Tacos"]
    return render_template("index.html", comida = comida)

if __name__ == "__main__":
    app.run(debug = True)