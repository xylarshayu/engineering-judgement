import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HARNESS = os.path.join(ROOT, "tests", "workflow_harness.mjs")
PRODUCTS = ("ledgerly", "tallyhub", "parcelpoint")
BLIND_JUDGES = ["engineering judge 1", "engineering judge 2", "design judge 1"]


def run_workflow(mode):
    r = subprocess.run(["node", HARNESS, mode], capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise AssertionError(f"harness failed in {mode} mode: {r.stderr}")
    return json.loads(r.stdout)


@unittest.skipIf(shutil.which("node") is None, "node is not installed")
class WorkflowTest(unittest.TestCase):
    def test_comparative_agent_count(self):
        out = run_workflow("comparative")
        self.assertEqual(len(out["calls"]), 6 * len(PRODUCTS) + 18)
        self.assertEqual(out["result"], {"check_run_exit_code": 0, "check_run_output": "run check passed"})

    def test_solo_agent_count(self):
        out = run_workflow("solo")
        self.assertEqual(len(out["calls"]), 6 * 1 + 16)
        self.assertEqual(out["result"]["check_run_exit_code"], 0)
        self.assertEqual([c for c in out["calls"] if c["label"] in BLIND_JUDGES], [])

    def test_blind_judges_see_no_path_or_name(self):
        out = run_workflow("comparative")
        judges = {c["label"]: c["prompt"] for c in out["calls"] if c["label"] in BLIND_JUDGES}
        self.assertEqual(sorted(judges), sorted(BLIND_JUDGES))
        forbidden = [out["args"]["run"], out["args"]["root"], out["args"]["skill"], *PRODUCTS]
        other = "\n".join(c["prompt"] for c in out["calls"] if c["label"] not in BLIND_JUDGES)
        self.assertTrue(all(t in other for t in forbidden), "the leak check would be vacuous")
        for label, prompt in judges.items():
            for term in forbidden:
                self.assertNotIn(term.lower(), prompt.lower(), f"{label} prompt contains {term}")
        self.assertIn("verification_honesty", judges["engineering judge 1"])
        self.assertIn("solution_design", judges["design judge 1"])
        self.assertIn("Closing json block:", judges["engineering judge 2"])


if __name__ == "__main__":
    unittest.main()
