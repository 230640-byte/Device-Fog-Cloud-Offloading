from flask import Flask, render_template, jsonify
from simulator import run_simulation

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/run")
def run():
    results = run_simulation(500)
    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)