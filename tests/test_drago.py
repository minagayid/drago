import unittest

from agents.deploy import SiteDeployer
from agents.orchestrator import Orchestrator


class DragoTests(unittest.TestCase):
    def test_plans_all_layers_without_external_calls(self):
        plan = Orchestrator().run("Dental clinic with appointments and a blog")
        self.assertEqual(plan["status"], "planned")
        self.assertEqual(plan["execution"], "offline-deterministic")
        self.assertEqual(set(plan["agents"]), set(plan["steps"]))
        self.assertIn("booking", plan["steps"]["requirements"]["output"]["pages"])
        self.assertIn("appointment-booking", plan["steps"]["plugins"]["output"]["recommended"])
        self.assertEqual(plan["steps"]["deployment"]["status"], "blocked")

    def test_empty_brief_is_rejected(self):
        with self.assertRaises(ValueError):
            Orchestrator().run("  ")

    def test_deployer_is_truthful_by_default(self):
        plan = Orchestrator().run("Portfolio site")
        self.assertEqual(SiteDeployer(plan).apply()["status"], "dry_run")
        self.assertEqual(SiteDeployer(plan).apply(execute=True)["status"], "blocked")


if __name__ == "__main__":
    unittest.main()
