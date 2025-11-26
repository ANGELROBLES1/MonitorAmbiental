from flask import Flask, request, jsonify

app = Flask(__name__)

data_buffer = []   # donde guardamos temporalmente los datos (en memoria)

@app.route("/")
def home():
    return "Gateway ESP32 ONLINE"


# === NUEVO ===
# Aceptar POST en /datos (lo que envía el ESP32)
# Mantener /data también por seguridad
@app.route("/datos", methods=["POST"])
@app.route("/data", methods=["POST"])
def receive_data():
    content = request.get_json()
    print("Dato recibido:", content)

    if not content:
        return jsonify({"status": "error", "reason": "payload vacío"}), 400

    data_buffer.append(content)

    # mantener solo los últimos 200
    if len(data_buffer) > 200:
        data_buffer.pop(0)

    return jsonify({"status": "ok"}), 200


# GET → Dashboard lee los datos aquí
@app.route("/datos", methods=["GET"])
def send_data():
    return jsonify(data_buffer)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
