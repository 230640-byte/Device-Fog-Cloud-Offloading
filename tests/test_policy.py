
import unittest

from fog_server import FogServer
from policy import choose_target


class TestOffloadingPolicy(unittest.TestCase):

    def create_task(self, privacy=False):

        return {
            "payload": 500,
            "complexity": 35,
            "deadline": 250,
            "privacy": privacy,
            "cloud_network_latency": 500
        }

    # Test 1: Privacy-sensitive tasks must not use Cloud.
    def test_privacy_task_not_sent_to_cloud(self):

        task = self.create_task(privacy=True)

        fog_servers = [
            FogServer("Fog 1", 18, 0.25, 100)
        ]

        result = choose_target(task, fog_servers)

        self.assertNotEqual(result["target"], "Cloud")

    # Test 2: Unavailable Fog node must not be selected.
    def test_unavailable_fog_not_selected(self):

        task = self.create_task()

        fog = FogServer("Fog 1", 18, 0.25, 100)
        fog.available = False

        result = choose_target(task, [fog])

        self.assertNotEqual(result["target"], "Fog 1")

    # Test 3: High-utilization Fog node must be rejected.
    def test_high_utilization_fog_rejected(self):

        task = self.create_task()

        fog = FogServer("Fog 1", 18, 0.90, 100)

        result = choose_target(task, [fog])

        self.assertNotEqual(result["target"], "Fog 1")

    # Test 4: Only selected Fog node utilization should increase.
    def test_only_selected_fog_utilization_increases(self):

        task = self.create_task()

        fog1 = FogServer("Fog 1", 10, 0.20, 100)
        fog2 = FogServer("Fog 2", 30, 0.20, 100)

        initial_fog1 = fog1.utilization
        initial_fog2 = fog2.utilization

        result = choose_target(task, [fog1, fog2])

        if result["target"] == "Fog 1":

            self.assertGreater(
                fog1.utilization,
                initial_fog1
            )

            self.assertEqual(
                fog2.utilization,
                initial_fog2
            )

        elif result["target"] == "Fog 2":

            self.assertGreater(
                fog2.utilization,
                initial_fog2
            )

            self.assertEqual(
                fog1.utilization,
                initial_fog1
            )

        else:

            self.assertEqual(
                fog1.utilization,
                initial_fog1
            )

            self.assertEqual(
                fog2.utilization,
                initial_fog2
            )

    # Test 5: Selected processing target must be valid.
    def test_selected_target_is_valid(self):

        task = self.create_task()

        fog_servers = [
            FogServer("Fog 1", 18, 0.25, 100),
            FogServer("Fog 2", 25, 0.40, 100),
            FogServer("Fog 3", 32, 0.30, 100)
        ]

        result = choose_target(task, fog_servers)

        valid_targets = [
            "Device",
            "Fog 1",
            "Fog 2",
            "Fog 3",
            "Cloud"
        ]

        self.assertIn(result["target"], valid_targets)

        self.assertGreater(result["latency"], 0)
        self.assertGreater(result["energy"], 0)

    # Test 6: Cloud should be selected when all Fog nodes are unavailable
    # and the task is more suitable for Cloud processing.
    def test_cloud_selected_when_fog_unavailable(self):

        task = {
            "payload": 500,
            "complexity": 35,
            "deadline": 250,
            "privacy": False,
            "cloud_network_latency": 150
        }

        fog_servers = [
            FogServer("Fog 1", 18, 0.25, 12),
            FogServer("Fog 2", 25, 0.40, 15),
            FogServer("Fog 3", 32, 0.30, 18)
        ]

        for fog in fog_servers:
            fog.available = False

        result = choose_target(task, fog_servers)

        self.assertEqual(result["target"], "Cloud")


if __name__ == "__main__":

    unittest.main(verbosity=2)
