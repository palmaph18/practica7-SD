from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/hola", methods=["GET"])
def hola_mundo():
    nombre_recibido= request.args.get("nombre", "Jesus") # Busca el parametro en la URL, el  primer valor "nombre" es lo que busca en la URL, el segundo valor "Jesus" es el valor por defecto
    return jsonify({"mensaje": f"Hola {nombre_recibido}"}) # Con f-strings para inyectar la variable en el texto

@app.route("/hola", methods=["POST"])
def hola_post():
    datos = request.get_json() # Lee el "payload" que enviaste desde tu cliente
    nombre = datos.get("nombre", "Jesus")
    return jsonify({"mensaje": f"Hola {nombre} (via POST)"})

@app.route("/clima", methods=["GET"])
def clima():
    return jsonify({
        "ciudad": "Guadalajara",
        "clima": {
            "temp": 32,
            "estado": "Soleado",
            "humedad": 12
        }
    })

if __name__ == "__main__":
    app.run(port=5000)
