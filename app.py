import os
from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Read application version from environment variable.
# If APP_VERSION is not set, use "v1".
APP_VERSION = os.getenv("APP_VERSION", "v1")


@app.route("/")
def home():
    return render_template(
        "index.html",
        version=APP_VERSION,
    )


@app.route("/api/status")
def status():
    return jsonify({
        "application": "devops-flask-demo",
        "version": APP_VERSION,
        "status": "running",
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
    }), 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080,
    )
