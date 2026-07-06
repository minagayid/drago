"""End-to-end tests for the DRAGO agent pipeline (stdlib unittest, no deps)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agents.orchestrator import Orchestrator  # noqa: E402
from drago import build  # noqa: E402


class TestPipeline(unittest.TestCase):
    def test_dental_brief_end_to_end(self):
        result = build("Dental clinic website")
        self.assertEqual(result["status"], "ok")
        plan = result["plan"]
        self.assertEqual(plan["requirements"]["vertical"], "dental")
        self.assertIn("appointment_booking", plan["requirements"]["features"])
        self.assertIn("book-appointment", plan["architecture"]["pages"])
        self.assertEqual(plan["seo"]["schema_type"], "Dentist")
        # Patient forms are collected -> security must escalate.
        self.assertEqual(plan["security"]["risk"], "high")
        self.assertIn("hipaa_review", plan["security"]["measures"])

    def test_ecommerce_brief_selects_commerce_stack(self):
        result = build("Online store for handmade jewelry")
        plan = result["plan"]
        self.assertIn("ecommerce", plan["requirements"]["features"])
        self.assertEqual(plan["theme"]["selected"], "Storefront")
        self.assertEqual(plan["deployment"]["hosting_tier"], "business")
        self.assertIn("pci_dss_checklist", plan["security"]["measures"])

    def test_unknown_vertical_falls_back(self):
        result = build("Something completely unrecognizable xyzzy")
        plan = result["plan"]
        self.assertEqual(plan["requirements"]["vertical"], "generic")
        self.assertEqual(result["status"], "ok")

    def test_every_stage_emits_reasoning(self):
        result = Orchestrator().run("Dental clinic website")
        self.assertEqual(len(result["trace"]), 7)
        for stage in result["trace"]:
            self.assertEqual(stage["status"], "ok", stage)
            self.assertTrue(stage["reasoning"], f"{stage['agent']} emitted no reasoning")

    def test_plugins_only_fill_theme_gaps(self):
        result = Orchestrator().run("Dental clinic website")
        plan = result["plan"]
        theme_covered = next(
            set(c["covers"]) for c in plan["theme"]["candidates"] if c["name"] == plan["theme"]["selected"]
        )
        for feature in plan["plugins"]["mapping"]:
            self.assertNotIn(feature, theme_covered)


if __name__ == "__main__":
    unittest.main()
