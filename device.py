
def process_on_device(task):

    complexity = task["complexity"]
    payload = task["payload"]

    latency = (
        60
        + (complexity * 3)
        + (payload * 0.12)
    )

    energy = 1.2 + (complexity * 0.025)

    return {
        "target": "Device",
        "latency": latency,
        "energy": energy
    }
