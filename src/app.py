import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    build_val = os.getenv("BUILD_ID", "local")
    return jsonify({
        "service": "sentradigitalbatam",
        "build": build_val,
        "build_id": build_val,
        "status": "ok"
    })

@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "detail": "healthy-v3"
    }), 200

if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", "5000")),
    )
