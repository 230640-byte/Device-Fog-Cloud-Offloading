
from device import process_on_device
from cloud_server import process_on_cloud

device_turn = 0


def choose_target(task, fog_servers):

    global device_turn

    source_region = task.get("source_region", "Region-1")
    inter_region_rtt = task.get("inter_region_rtt", 100)

    available_options = []
    fog_candidates = []

    # Device-1
    device1_network = (
        0 if source_region == "Region-1"
        else inter_region_rtt
    )

    device1_task = dict(task)
    device1_task["network_latency"] = device1_network

    device1_result = process_on_device(
        device1_task, "Device-1", "Region-1"
    )

    device1_result["network_latency"] = device1_network
    available_options.append(device1_result)

    # Device-2
    device2_network = (
        0 if source_region == "Region-2"
        else inter_region_rtt
    )

    device2_task = dict(task)
    device2_task["network_latency"] = device2_network

    device2_result = process_on_device(
        device2_task, "Device-2", "Region-2"
    )

    device2_result["network_latency"] = device2_network
    available_options.append(device2_result)

    # Cloud
    cloud_task = dict(task)

    cloud_network = (
        task.get("cloud_network_latency", 180)
        + (inter_region_rtt if source_region != "Region-2" else 0)
    )

    cloud_task["cloud_network_latency"] = cloud_network

    cloud_result = process_on_cloud(
        cloud_task, "Cloud-1", "Region-2"
    )

    cloud_result["network_latency"] = (
        cloud_network if source_region != "Region-2" else 0
    )

    available_options.append(cloud_result)

    # Fog nodes
    for fog in fog_servers:

        result = fog.estimate_task(task)

        if result is None:
            continue

        network_delay = (
            0 if source_region == fog.region
            else inter_region_rtt
        )

        result["latency"] = round(
            result["latency"] + network_delay, 2
        )

        result["network_latency"] = network_delay

        fog_candidates.append((fog, result))
        available_options.append(result)

    # Privacy restriction
    if task.get("privacy", False):

        available_options = [
            option for option in available_options
            if option["target"] != "Cloud-1"
        ]

    # Deadline filtering
    suitable_options = [
        option for option in available_options
        if option["latency"] <= task["deadline"]
    ]

    # Select the best option
    if suitable_options:

        best_score = min(
            option["latency"] + option["energy"] * 3
            for option in suitable_options
        )

        best_options = [
            option for option in suitable_options
            if abs(
                option["latency"] + option["energy"] * 3
                - best_score
            ) < 0.000001
        ]

        selected = best_options[
            device_turn % len(best_options)
        ]

        device_turn += 1

    else:

        selected = min(
            available_options,
            key=lambda option: option["latency"]
        )

    # Update utilization of selected Fog node
    for fog, result in fog_candidates:

        if result["target"] == selected["target"]:
            fog.process_task()
            break

    return selected
