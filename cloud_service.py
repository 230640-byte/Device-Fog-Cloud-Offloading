
from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# Cloud node configuration
NODE_ID = os.environ.get("NODE_ID", "Cloud-1")
REGION = os.environ.get("REGION", "Region-2")


@app.route("/health")
def health():
    return jsonify({
        "service": "Cloud",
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
    network_latency = task.get("cloud_network_latency", 180)

    processing_latency = complexity * 1.5

    total_latency = network_latency + processing_latency

    energy = 5.0

    return jsonify({
        "target": "Cloud",
        "node_id": NODE_ID,
        "region": REGION,
        "latency": round(total_latency, 2),
        "energy": round(energy, 2)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
