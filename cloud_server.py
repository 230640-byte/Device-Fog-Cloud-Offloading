
def process_on_cloud(task):

    network_latency = task["cloud_network_latency"]

    processing_latency = task["complexity"] * 1.5

    total_latency = network_latency + processing_latency

    energy = 5.0

    return {
        "target": "Cloud",
        "latency": total_latency,
        "energy": energy
    }
