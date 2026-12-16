
class FogServer:

    def __init__(
        self,
        name,
        base_latency,
        utilization,
        bandwidth,
        region="Region-1"
    ):
        self.name = name
        self.region = region
        self.base_latency = base_latency
        self.utilization = utilization
        self.bandwidth = bandwidth
        self.available = True

    def estimate_task(self, task):

        # Check node availability and utilization
        if not self.available or self.utilization >= 0.85:
            return None

        # Calculate network transfer time
        transfer_time = (
            task["payload"] * 8
        ) / self.bandwidth

        # Calculate queue waiting time
        queue_time = self.utilization * 70

        # Calculate processing time
        processing_time = task["complexity"] * 2

        total_latency = (
            self.base_latency
            + transfer_time
            + queue_time
            + processing_time
        )

        # Calculate energy consumption
        energy = 2.4 + (
            task["complexity"] * 0.015
        )

        return {
            "target": self.name,
            "region": self.region,
            "latency": round(total_latency, 2),
            "energy": round(energy, 2),
            "utilization": round(self.utilization * 100, 2)
        }

    def process_task(self):

        # Increase utilization after processing
        self.utilization = min(
            0.84,
            self.utilization + 0.01
        )

    def fail(self):
        self.available = False

    def recover(self):
        self.available = True
