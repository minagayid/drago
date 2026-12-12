import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

import drago
from agents.deploy import SiteDeployer


class PlanConsistencyTests(unittest.TestCase):
    def invoke(self, command, brief):
        output = io.StringIO()
        with redirect_stdout(output):
            drago.main([command, "--brief", brief])
        return output.getvalue()

    def test_same_plan_and_no_external_actions(self):
        brief = "Dental clinic with appointments and a blog"
        with patch("socket.socket.connect", side_effect=AssertionError) as connect, \
             patch("subprocess.Popen", side_effect=AssertionError) as process:
            first = self.invoke("build", brief)
            second = self.invoke("build", brief)
            self.assertEqual(first, second)
            self.assertEqual(first, self.invoke("build", "  Dental clinic  with appointments and a blog  "))
            result = json.loads(self.invoke("dry-run", brief))
            self.assertEqual(result["plan"], json.loads(first))
            self.assertEqual(result["status"], "dry_run")
            self.assertEqual(result["side_effects"], [])
            deployment = result["plan"]["steps"]["deployment"]
            self.assertEqual(deployment["status"], "blocked")
            self.assertIsNone(deployment["output"]["provider"])
            blocked = SiteDeployer(result["plan"]).apply(execute=True)
            self.assertEqual(blocked["status"], "blocked")
            self.assertEqual(blocked["side_effects"], [])
            for key in ("reason", "required_before_execution"):
                self.assertEqual(blocked[key], deployment["output"][key])
            connect.assert_not_called()
            process.assert_not_called()

    def test_invalid_input_never_emits_a_plan(self):
        error = io.StringIO()
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(error), self.assertRaises(SystemExit) as exc:
            drago.main(["dry-run", "--brief", "  "])
        self.assertEqual(exc.exception.code, 2)
        self.assertEqual(output.getvalue(), "")
        self.assertIn("non-space", error.getvalue())
