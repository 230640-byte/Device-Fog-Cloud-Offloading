
from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# Fog node configuration
NODE_ID = os.environ.get("NODE_ID", "Fog-1")
REGION = os.environ.get("REGION", "Region-1")


@app.route("/health")
def health():
    return jsonify({
        "service": "Fog",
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

    base_latency = 18
    utilization = 0.30
    bandwidth = 20

    transfer_time = (payload * 8) / bandwidth
    queue_time = utilization * 70
    processing_time = complexity * 2

    total_latency = (
        base_latency
        + transfer_time
        + queue_time
        + processing_time
    )

    energy = 2.4 + (complexity * 0.015)

    return jsonify({
        "target": "Fog",
        "node_id": NODE_ID,
        "region": REGION,
        "latency": round(total_latency, 2),
        "energy": round(energy, 2)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
