# app.py
from flask import Flask, request, jsonify
from combinacion import encontrar_combinacion

app = Flask(__name__)

@app.route("/buscar-combinacion", methods=["POST"])
def buscar_combinacion_api():
    try:
        datos = request.get_json(force=True)

        # Validación mínima del JSON recibido
        if not all(k in datos for k in ["valor", "candidatos totales", "candidatos descalificados"]):
            return jsonify({"error": "Faltan campos requeridos en el JSON"}), 400

        resultado = encontrar_combinacion(datos)

        # Retornar lista vacía si no hay combinación
        return jsonify(resultado if resultado else [])

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
