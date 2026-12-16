
def process_on_device(task, device_name="Device-1", region="Region-1"):

    complexity = task["complexity"]
    payload = task["payload"]

    latency = (
        60
        + (complexity * 3)
        + (payload * 0.12)
    )

    energy = 1.2 + (complexity * 0.025)

    return {
        "target": device_name,
        "region": region,
        "latency": round(latency, 2),
        "energy": round(energy, 2)
    }
