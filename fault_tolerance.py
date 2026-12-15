
import random

from fog_server import FogServer
from policy import choose_target


def run_fault_experiment():

    random.seed(7)

    scenarios = {
        "Normal": [],
        "Fog 1 Failure": ["Fog 1"],
        "Two Fog Failures": ["Fog 1", "Fog 2"],
        "All Fog Failures": ["Fog 1", "Fog 2", "Fog 3"]
    }

    for scenario, failed_nodes in scenarios.items():

        fog_servers = [
            FogServer("Fog 1", 18, 0.25, 30),
            FogServer("Fog 2", 25, 0.30, 30),
            FogServer("Fog 3", 32, 0.35, 30)
        ]

        for fog in fog_servers:
            if fog.name in failed_nodes:
                fog.available = False

        total_tasks = 200
        successful_tasks = 0
        cloud_tasks = 0
        device_tasks = 0
        fog_tasks = 0
        latencies = []

        for i in range(total_tasks):

            task = {
                "payload": random.randint(80, 500),
                "complexity": random.randint(5, 35),
                "deadline": 250,
                "privacy": random.random() < 0.20,
                "cloud_network_latency": random.uniform(150, 265)
            }

            result = choose_target(task, fog_servers)

            latencies.append(result["latency"])

            if result["latency"] <= task["deadline"]:
                successful_tasks += 1

            if result["target"] == "Cloud":
                cloud_tasks += 1

            elif result["target"] == "Device":
                device_tasks += 1

            else:
                fog_tasks += 1

        success_rate = (successful_tasks / total_tasks) * 100

        average_latency = sum(latencies) / total_tasks

        print("\nScenario:", scenario)
        print("-" * 40)

        print("Failed Fog Nodes:", failed_nodes)
        print("Deadline Success:", round(success_rate, 2), "%")
        print("Average Latency:", round(average_latency, 2), "ms")
        print("Device Tasks:", device_tasks)
        print("Fog Tasks:", fog_tasks)
        print("Cloud Tasks:", cloud_tasks)


if __name__ == "__main__":
    run_fault_experiment()
