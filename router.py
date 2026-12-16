
from flask import Flask, request, Response
import urllib.request
import urllib.error

app = Flask(__name__)

NODES = {
    "device2": ("http://device2:5001",),
    "fog3": ("http://fog3:5002",),
    "cloud": ("http://cloud:5003",)
}

@app.route("/proxy/<node>/<path:resource>", methods=["GET", "POST"])
def proxy(node, resource):

    if node not in NODES:
        return {"error": "Unknown node"}, 404

    target_url = NODES[node][0] + "/" + resource

    data = request.get_data()

    req = urllib.request.Request(
        target_url,
        data=data if request.method == "POST" else None,
        headers={
            "Content-Type": request.headers.get(
                "Content-Type", "application/json"
            )
        },
        method=request.method
    )

    try:
        result = urllib.request.urlopen(req, timeout=10)
        return Response(
            result.read(),
            status=result.status,
            content_type=result.headers.get("Content-Type")
        )

    except urllib.error.HTTPError as error:
        return Response(
            error.read(),
            status=error.code,
            content_type=error.headers.get("Content-Type")
        )

    except Exception as error:
        return {"error": str(error)}, 502


@app.route("/health")
def health():
    return {"service": "Regional Router", "status": "running"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
