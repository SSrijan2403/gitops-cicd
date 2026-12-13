
from flask import Flask, jsonify
import os

app = Flask(__name__)

APP_NAME = "GitOps CI/CD Demo"
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": APP_NAME,
        "version": APP_VERSION,
        "message": "Welcome to our GitOps CI/CD project!"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/ready", methods=["GET"])
def readiness():
    return jsonify({
        "status": "ready"
    }), 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080,
        debug=False
    )
