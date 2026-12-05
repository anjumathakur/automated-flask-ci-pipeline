from flask import Flask, jsonify
import os
from datetime import datetime, timezone

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify(
        message="DevOps CI/CD Flask starter is running",
        environment=os.getenv("APP_ENV", "development"),
        timestamp=datetime.now(timezone.utc).isoformat()
    )

@app.get("/health")
def health():
    return jsonify(status="healthy"), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
