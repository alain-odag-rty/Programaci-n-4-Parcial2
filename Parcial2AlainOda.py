
from flask import Flask, render_template, jsonify

from servicios.base_banco_mundial import obtener_vacunas


# Crear la aplicación Flask
app = Flask(__name__)


# Mostrar la página principal
@app.route("/")
def inicio():
    return render_template("index.html")


# Consultar todos los registros de vacunación
@app.route("/vacunas", methods=["GET"])
def listar_vacunas():
    try:
        registros = obtener_vacunas()

        return jsonify({
            "pais": "Panamá",
            "indicador": "SH.IMM.MEAS",
            "periodo": "1983-2018",
            "total_registros": len(registros),
            "registros": registros
        }), 200

    except Exception as error:
        return jsonify({
            "error": "No fue posible obtener los datos.",
            "detalle": str(error)
        }), 503


# Consultar la vacunación de un año específico
@app.route("/vacunas/<int:anio>", methods=["GET"])
def consultar_vacuna(anio):
    try:
        registros = obtener_vacunas()

        for registro in registros:
            if registro["anio"] == anio:
                return jsonify(registro), 200

        return jsonify({
            "error": "No se encontraron datos para el año solicitado.",
            "anio": anio
        }), 404

    except Exception as error:
        return jsonify({
            "error": "No fue posible obtener los datos.",
            "detalle": str(error)
        }), 503


# Iniciar el servidor
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
