
import random

from fog_server import FogServer
from policy import choose_target
from cloud_server import process_on_cloud


def percentile(values, percentage):

    sorted_values = sorted(values)

    if not sorted_values:
        return 0

    index = int(
        (percentage / 100) * len(sorted_values) + 0.999999
    ) - 1

    index = max(0, min(index, len(sorted_values) - 1))

    return sorted_values[index]


def run_simulation(number_of_tasks=500):

    random.seed(7)

    fog_servers = [
        FogServer("Fog 1", 18, 0.25, 12),
        FogServer("Fog 2", 25, 0.40, 15),
        FogServer("Fog 3", 32, 0.30, 18)
    ]

    proposed_latencies = []
    baseline_latencies = []

    proposed_energy = []
    baseline_energy = []

    counts = {
        "Device": 0,
        "Fog 1": 0,
        "Fog 2": 0,
        "Fog 3": 0,
        "Cloud": 0
    }

    deadline_success = 0

    fog_peak_util = max(
        fog.utilization for fog in fog_servers
    )

    for i in range(number_of_tasks):

        task = {
            "payload": random.randint(80, 500),
            "complexity": random.randint(5, 35),
            "deadline": 250,
            "privacy": random.random() < 0.20,
            "cloud_network_latency": random.uniform(150, 265)
        }

        # Update fog conditions.
        for fog in fog_servers:

            fog.utilization = max(
                0.10,
                min(
                    0.84,
                    fog.utilization + random.uniform(-0.02, 0.02)
                )
            )

            fog.available = random.random() < 0.975

            # Vary bandwidth between tasks.
            fog.bandwidth = random.uniform(12, 35)

            fog_peak_util = max(
                fog_peak_util,
                fog.utilization
            )

        # Proposed offloading policy.
        result = choose_target(task, fog_servers)

        proposed_latencies.append(result["latency"])

        proposed_energy.append(result["energy"])

        counts[result["target"]] += 1

        if result["latency"] <= task["deadline"]:
            deadline_success += 1

        # Cloud-only baseline using same network conditions.
        baseline = process_on_cloud(task)

        baseline_latencies.append(baseline["latency"])

        baseline_energy.append(baseline["energy"])

    avg_energy = sum(proposed_energy) / number_of_tasks

    baseline_avg_energy = (
        sum(baseline_energy) / number_of_tasks
    )

    energy_saving = (
        (baseline_avg_energy - avg_energy)
        / baseline_avg_energy
    ) * 100

    return {

        "tasks": number_of_tasks,

        "counts": counts,

        "deadline_success": round(
            (deadline_success / number_of_tasks) * 100, 2
        ),

        "energy_saving": round(energy_saving, 2),

        "average_energy": round(avg_energy, 2),

        "baseline_energy": round(baseline_avg_energy, 2),

        "p50": round(
            percentile(proposed_latencies, 50), 2
        ),

        "p99": round(
            percentile(proposed_latencies, 99), 2
        ),

        "p999": round(
            percentile(proposed_latencies, 99.9), 2
        ),

        "baseline_p50": round(
            percentile(baseline_latencies, 50), 2
        ),

        "baseline_p99": round(
            percentile(baseline_latencies, 99), 2
        ),

        "baseline_p999": round(
            percentile(baseline_latencies, 99.9), 2
        ),

        "fog_peak_util": round(
            fog_peak_util * 100, 2
        ),

        "note": "Simulation estimates only. Not real hardware measurements."
    }
