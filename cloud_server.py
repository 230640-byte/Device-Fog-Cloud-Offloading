
def process_on_cloud(task, cloud_name="Cloud-1", region="Region-2"):

    network_latency = task["cloud_network_latency"]

    processing_latency = task["complexity"] * 1.5

    total_latency = network_latency + processing_latency

    energy = 5.0

    return {
        "target": cloud_name,
        "region": region,
        "latency": round(total_latency, 2),
        "energy": energy
    }
