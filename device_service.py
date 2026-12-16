
from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# Device configuration
NODE_ID = os.environ.get("NODE_ID", "Device-1")
REGION = os.environ.get("REGION", "Region-1")


@app.route("/health")
def health():
    return jsonify({
        "service": "Device",
        "node_id": NODE_ID,
        "region": REGION,
        "status": "running"
    })


@app.route("/process", methods=["POST"])
def process():

    task = request.get_json()

    if not task:
        return jsonify({"error": "Task data required"}), 400

    complexity = task.get("complexity", 10)
    payload = task.get("payload", 100)

    latency = 60 + (complexity * 3) + (payload * 0.12)
    energy = 1.2 + (complexity * 0.025)

    return jsonify({
        "target": "Device",
        "node_id": NODE_ID,
        "region": REGION,
        "latency": round(latency, 2),
        "energy": round(energy, 2)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
