
from device import process_on_device
from cloud_server import process_on_cloud


def choose_target(task, fog_servers):

    # Device option
    device_result = process_on_device(task)

    # Cloud option
    cloud_result = process_on_cloud(task)

    available_options = [device_result, cloud_result]

    fog_candidates = []

    # Check available Fog nodes
    for fog in fog_servers:

        result = fog.estimate_task(task)

        if result is not None:
            fog_candidates.append((fog, result))
            available_options.append(result)

    # Privacy restriction
    if task["privacy"]:

        available_options = [
            option for option in available_options
            if option["target"] != "Cloud"
        ]

    # Filter deadline-satisfying options
    suitable_options = [
        option for option in available_options
        if option["latency"] <= task["deadline"]
    ]

    if suitable_options:

        selected = min(
            suitable_options,
            key=lambda option: (
                option["latency"] + option["energy"] * 3
            )
        )

    else:

        selected = min(
            available_options,
            key=lambda option: option["latency"]
        )

    # Increase utilization only on selected Fog node
    for fog, result in fog_candidates:

        if result["target"] == selected["target"]:

            fog.process_task()
            break

    return selected
