import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return jsonify({"mensaje": "API funcionando"})

@app.route("/saludo/<nombre>")
def saludo(nombre):
    return jsonify({"saludo": f"Hola, {nombre}"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)