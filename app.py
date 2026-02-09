from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def info():
    return jsonify({
        "nombre": "Henry Alexander Garcia Montufar",
        "cancion_favorita": "El Mounstro del armario"
    })

if __name__ == "__main__":
    app.run(debug=True)

