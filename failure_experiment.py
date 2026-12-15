
from simulator import run_simulation


def run_failure_experiment():

    print("\nFOG NODE FAILURE EXPERIMENT")
    print("=" * 50)

    print("\nExperiment 1: Normal Conditions")

    normal_results = run_simulation(500)

    print(
        "Deadline Success:",
        normal_results["deadline_success"], "%"
    )

    print(
        "P99 Latency:",
        normal_results["p99"], "ms"
    )

    print(
        "Task Distribution:",
        normal_results["counts"]
    )

    print("\nExperiment 2: Multiple Workloads")

    for workload in [200, 500, 1000]:

        results = run_simulation(workload)

        print("\nTasks:", workload)

        print(
            "Deadline Success:",
            results["deadline_success"], "%"
        )

        print(
            "P99 Latency:",
            results["p99"], "ms"
        )

        print(
            "Fog Utilization:",
            results["fog_peak_util"], "%"
        )

    print("\nExperiment completed.")


if __name__ == "__main__":

    run_failure_experiment()
