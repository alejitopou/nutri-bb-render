from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "nutri_bb_secret_key_render")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
PACIENTES_FILE = os.path.join(DATA_DIR, "pacientes.json")
CONSULTAS_FILE = os.path.join(DATA_DIR, "consultas.json")

os.makedirs(DATA_DIR, exist_ok=True)


def leer_json(ruta):
    if not os.path.exists(ruta):
        return []
    with open(ruta, "r", encoding="utf-8") as archivo:
        try:
            return json.load(archivo)
        except json.JSONDecodeError:
            return []


def guardar_json(ruta, datos):
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


def calcular_imc(peso, altura):
    return round(peso / (altura ** 2), 2)


def diagnosticar_imc(imc):
    if imc < 18.5:
        return "Bajo peso"
    if 18.5 <= imc <= 24.9:
        return "Peso normal"
    if 25 <= imc <= 29.9:
        return "Sobrepeso"
    return "Obesidad"


def requiere_login():
    return "nutriologo" in session


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()

        if not nombre:
            return render_template("login.html", error="Debe ingresar el nombre del nutriólogo.")

        session["nutriologo"] = nombre
        return redirect(url_for("panel"))

    return render_template("login.html")


@app.route("/panel")
def panel():
    if not requiere_login():
        return redirect(url_for("login"))

    pacientes = leer_json(PACIENTES_FILE)
    return render_template("panel.html", nutriologo=session["nutriologo"], pacientes=pacientes)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/api/pacientes", methods=["GET"])
def listar_pacientes():
    if not requiere_login():
        return jsonify({"error": "No autorizado"}), 401

    pacientes = leer_json(PACIENTES_FILE)
    return jsonify(pacientes)


@app.route("/api/pacientes", methods=["POST"])
def crear_paciente():
    if not requiere_login():
        return jsonify({"error": "No autorizado"}), 401

    data = request.get_json()

    nombre = data.get("nombre", "").strip()
    edad = int(data.get("edad", 0))
    peso = float(data.get("peso", 0))
    altura = float(data.get("altura", 0))

    if not nombre or edad <= 0 or peso <= 0 or altura <= 0:
        return jsonify({"error": "Datos inválidos del paciente."}), 400

    pacientes = leer_json(PACIENTES_FILE)
    imc = calcular_imc(peso, altura)

    paciente = {
        "id": int(datetime.now().timestamp() * 1000),
        "nombre": nombre,
        "edad": edad,
        "peso": peso,
        "altura": altura,
        "imc": imc,
        "diagnostico": diagnosticar_imc(imc)
    }

    pacientes.append(paciente)
    guardar_json(PACIENTES_FILE, pacientes)

    return jsonify(paciente), 201


@app.route("/api/consultas", methods=["GET"])
def listar_consultas():
    if not requiere_login():
        return jsonify({"error": "No autorizado"}), 401

    consultas = leer_json(CONSULTAS_FILE)
    consultas.sort(key=lambda consulta: consulta["timestamp"], reverse=True)
    return jsonify(consultas)


@app.route("/api/consultas", methods=["POST"])
def crear_consulta():
    if not requiere_login():
        return jsonify({"error": "No autorizado"}), 401

    data = request.get_json()

    paciente_id = int(data.get("paciente_id", 0))
    fecha = data.get("fecha", "").strip()
    hora = data.get("hora", "").strip()
    evolucion = data.get("evolucion", "").strip()
    plan = data.get("plan", "").strip()

    if not paciente_id or not fecha or not hora or not evolucion or not plan:
        return jsonify({"error": "Todos los campos de la consulta son obligatorios."}), 400

    pacientes = leer_json(PACIENTES_FILE)
    paciente = next((p for p in pacientes if p["id"] == paciente_id), None)

    if not paciente:
        return jsonify({"error": "Paciente no encontrado."}), 404

    fecha_hora = datetime.strptime(f"{fecha} {hora}", "%Y-%m-%d %H:%M")

    consulta = {
        "id": int(datetime.now().timestamp() * 1000),
        "paciente_id": paciente_id,
        "paciente_nombre": paciente["nombre"],
        "fecha": fecha,
        "hora": hora,
        "evolucion": evolucion,
        "plan": plan,
        "nutriologo": session["nutriologo"],
        "timestamp": fecha_hora.timestamp()
    }

    consultas = leer_json(CONSULTAS_FILE)
    consultas.append(consulta)
    guardar_json(CONSULTAS_FILE, consultas)

    return jsonify(consulta), 201


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
