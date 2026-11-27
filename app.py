from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <div style="font-family: sans-serif; text-align: center; margin-top: 50px;">
        <h1>¡Hola desde GitHub Codespaces! 🚀</h1>
        <p>Este entorno se ejecutó 100% en la nube sin instalar nada localmente.</p>
        <p><b>Usuario del contenedor:</b> {}</p>
    </div>
    """.format(os.getenv("USER", "codespace"))

@app.route("/api/estado")
def estado():
    return jsonify({
        "estado": "activo",
        "entorno": "GitHub Codespaces",
        "mensaje": "API funcionando correctamente"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
