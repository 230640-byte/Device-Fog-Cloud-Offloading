
from flask import Flask, render_template, jsonify, request
from simulator import run_simulation
import urllib.request
import urllib.error
import json

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/run")
def run():
    results = run_simulation(500)
    return jsonify(results)


@app.route("/api/offload", methods=["POST"])
def offload():

    task = request.get_json()

    if not task:
        return jsonify({"error": "Task data required"}), 400

    task.setdefault("complexity", 20)
    task.setdefault("payload", 200)
    task.setdefault("cloud_network_latency", 180)
    task.setdefault("deadline", 250)
    task.setdefault("privacy", False)

    # Processing nodes in Region 1 and Region 2
    services = {
        "Device-1": "http://device1:5001/process",
        "Device-2": "http://router:8000/proxy/device2/process",
        "Fog-1": "http://fog1:5002/process",
        "Fog-2": "http://fog2:5002/process",
        "Fog-3": "http://router:8000/proxy/fog3/process",
        "Cloud-1": "http://router:8000/proxy/cloud/process"
    }

    results = []
    failed_nodes = []

    data = json.dumps(task).encode()

    for name, url in services.items():

        # Do not send private tasks to cloud
        if task["privacy"] and name == "Cloud-1":
            continue

        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        try:
            response = urllib.request.urlopen(req, timeout=10)
            result = json.loads(response.read().decode())

            results.append(result)

        except Exception as error:
            print(name, "service error:", error)
            failed_nodes.append(name)

    if not results:
        return jsonify({
            "error": "No services available",
            "failed_nodes": failed_nodes
        }), 503

    # Select nodes that meet the deadline
    suitable = [
        result for result in results
        if result["latency"] <= task["deadline"]
    ]

    if suitable:
        selected = min(
            suitable,
            key=lambda x: x["latency"] + x["energy"] * 3
        )
        decision = "Deadline and energy based offloading"

    else:
        selected = min(
            results,
            key=lambda x: x["latency"]
        )
        decision = "No node met deadline; selected fastest available node"

    return jsonify({
        "selected": selected,
        "all_results": results,
        "failed_nodes": failed_nodes,
        "available_nodes": len(results),
        "decision": decision
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
