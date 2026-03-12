import os
from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="citas_eps"
)

cursor = conexion.cursor()

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/registro", methods=["GET","POST"])
def registro():

    if request.method == "POST":

        nombre = request.form["nombre"]
        telefono = request.form["telefono"]

        sql = "INSERT INTO pacientes(nombre,telefono) VALUES(%s,%s)"
        valores = (nombre,telefono)

        cursor.execute(sql,valores)
        conexion.commit()

        return redirect("/pacientes")

    return render_template("registro.html")


@app.route("/pacientes")
def pacientes():

    cursor.execute("SELECT * FROM pacientes")
    datos = cursor.fetchall()

    return render_template("pacientes.html", pacientes=datos)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT",5000)))