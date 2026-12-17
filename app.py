from flask import Flask, jsonify, request

app = Flask(__name__)


def suma(a, b):
    """Devuelve la suma de dos números."""
    return a + b


@app.route("/")
def inicio():
    """Ruta principal: confirma que la aplicación está activa."""
    return jsonify(mensaje="Hola desde el pipeline CI/CD")


@app.route("/suma")
def ruta_suma():
    """Suma los parámetros a y b recibidos en la URL."""
    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)
    if a is None or b is None:
        return jsonify(error="Faltan los parámetros a y b"), 400
    return jsonify(resultado=suma(a, b))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
