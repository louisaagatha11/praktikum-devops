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
        "status": "error"
    })

@app.get("/health")
def health():
    return jsonify({
        "status": "error",
        "detail": "healthy-v3"
    }), 200

if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", "5000")),
    )
