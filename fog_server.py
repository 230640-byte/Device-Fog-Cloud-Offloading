
class FogServer:

    def __init__(self, name, base_latency, utilization, bandwidth):
        self.name = name
        self.base_latency = base_latency
        self.utilization = utilization
        self.bandwidth = bandwidth
        self.available = True

    def estimate_task(self, task):

        if not self.available or self.utilization >= 0.85:
            return None

        transfer_time = (task["payload"] * 8) / self.bandwidth

        queue_time = self.utilization * 70

        processing_time = task["complexity"] * 2

        total_latency = (
            self.base_latency
            + transfer_time
            + queue_time
            + processing_time
        )

        energy = 2.4 + (task["complexity"] * 0.015)

        return {
            "target": self.name,
            "latency": total_latency,
            "energy": energy
        }

    def process_task(self):

        self.utilization = min(
            0.84,
            self.utilization + 0.01
        )
