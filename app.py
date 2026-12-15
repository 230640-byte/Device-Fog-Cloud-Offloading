
from flask import Flask, render_template, jsonify, request
from simulator import run_simulation
import urllib.request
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

    services = {
        "Device": "http://device:5001/process",
        "Fog": "http://fog:5002/process",
        "Cloud": "http://cloud:5003/process"
    }

    results = []

    for name, url in services.items():

        if task["privacy"] and name == "Cloud":
            continue

        data = json.dumps(task).encode()

        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        try:
            response = urllib.request.urlopen(req, timeout=5)
            result = json.loads(response.read().decode())
            results.append(result)

        except Exception as error:
            print(name, "service error:", error)

    if not results:
        return jsonify({"error": "No services available"}), 503

    suitable = [
        result for result in results
        if result["latency"] <= task["deadline"]
    ]

    if suitable:
        selected = min(
            suitable,
            key=lambda x: x["latency"] + x["energy"] * 3
        )
    else:
        selected = min(
            results,
            key=lambda x: x["latency"]
        )

    return jsonify({
        "selected": selected,
        "all_results": results,
        "decision": "Deadline and energy based offloading"
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
