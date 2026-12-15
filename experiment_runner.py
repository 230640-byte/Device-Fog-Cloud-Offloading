
from simulator import run_simulation


def run_experiments():

    workloads = [200, 500, 1000]

    print("\nDEVICE, FOG AND CLOUD OFFLOADING")
    print("MULTIPLE WORKLOAD EXPERIMENTS")
    print("=" * 65)

    for workload in workloads:

        results = run_simulation(workload)

        print("\nNumber of Tasks:", workload)
        print("-" * 45)

        print(
            "Deadline Success:",
            results["deadline_success"], "%"
        )

        print(
            "Energy Saving:",
            results["energy_saving"], "%"
        )

        print(
            "Average Energy:",
            results["average_energy"]
        )

        print(
            "P50 Latency:",
            results["p50"], "ms"
        )

        print(
            "P99 Latency:",
            results["p99"], "ms"
        )

        print(
            "P99.9 Latency:",
            results["p999"], "ms"
        )

        print(
            "Fog Peak Utilization:",
            results["fog_peak_util"], "%"
        )

        print("\nTask Distribution:")

        for location, count in results["counts"].items():

            print(location, ":", count)

        print("=" * 65)


if __name__ == "__main__":

    run_experiments()
