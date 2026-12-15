
from fog_server import FogServer
from policy import choose_target


def create_task():
    return {
        "payload": 500,
        "complexity": 35,
        "deadline": 250,
        "privacy": False,
        "cloud_network_latency": 500
    }


def test_privacy_task_not_sent_to_cloud():

    task = create_task()
    task["privacy"] = True

    fog = FogServer("Fog 1", 10, 0.20, 100)

    result = choose_target(task, [fog])

    assert result["target"] != "Cloud"


def test_unavailable_fog_not_selected():

    task = create_task()

    fog = FogServer("Fog 1", 10, 0.20, 100)
    fog.available = False

    result = choose_target(task, [fog])

    assert result["target"] != "Fog 1"


def test_high_utilization_fog_rejected():

    task = create_task()

    fog = FogServer("Fog 1", 10, 0.90, 100)

    result = choose_target(task, [fog])

    assert result["target"] != "Fog 1"


def test_only_selected_fog_utilization_increases():

    task = create_task()

    fog1 = FogServer("Fog 1", 10, 0.20, 100)
    fog2 = FogServer("Fog 2", 100, 0.80, 100)

    old_util1 = fog1.utilization
    old_util2 = fog2.utilization

    result = choose_target(task, [fog1, fog2])

    assert result["target"] == "Fog 1"
    assert fog1.utilization > old_util1
    assert fog2.utilization == old_util2


def test_selected_target_is_valid():

    task = create_task()

    fog = FogServer("Fog 1", 10, 0.20, 100)

    result = choose_target(task, [fog])

    valid_targets = [
        "Device",
        "Fog 1",
        "Cloud"
    ]

    assert result["target"] in valid_targets


def test_cloud_selected_when_all_fog_unavailable():

    task = create_task()
    task["cloud_network_latency"] = 150

    fog1 = FogServer("Fog 1", 10, 0.20, 100)
    fog2 = FogServer("Fog 2", 20, 0.30, 100)

    fog1.available = False
    fog2.available = False

    result = choose_target(task, [fog1, fog2])

    assert result["target"] == "Cloud"
