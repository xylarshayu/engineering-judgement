import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HARNESS = os.path.join(ROOT, "tests", "workflow_harness.mjs")
PRODUCTS = ("ledgerly", "tallyhub", "parcelpoint")
BLIND_JUDGES = ["engineering judge 1", "engineering judge 2", "design judge 1"]


def run_workflow(mode, leaks=0):
    env = {**os.environ, "BUNDLE_LEAKS": str(leaks)}
    r = subprocess.run(["node", HARNESS, mode], capture_output=True, text=True, timeout=60, env=env)
    if r.returncode:
        raise AssertionError(f"harness failed in {mode} mode: {r.stderr}")
    return json.loads(r.stdout)


@unittest.skipIf(shutil.which("node") is None, "node is not installed")
class WorkflowTest(unittest.TestCase):
    def test_comparative_agent_count(self):
        out = run_workflow("comparative")
        self.assertEqual(len(out["calls"]), 6 * len(PRODUCTS) + 20)
        self.assertEqual(out["result"], {"check_run_exit_code": 0, "check_run_output": "run check passed"})
        labels = [c["label"] for c in out["calls"]]
        self.assertLess(labels.index("bundle check 1"), labels.index("judge folders"))
        anonymize = next(c["prompt"] for c in out["calls"] if c["label"] == "anonymize")
        self.assertIn("--extra-terms /runs/r1/private/extra-terms.tsv", anonymize)

    def test_bundle_leak_reanonymizes_then_rechecks(self):
        labels = [c["label"] for c in run_workflow("comparative", leaks=1)["calls"]]
        i = labels.index("bundle check 1")
        self.assertEqual(labels[i:i + 4], ["bundle check 1", "anonymize again", "bundle check 2", "judge folders"])

    def test_bundle_that_keeps_leaking_stops_before_judging(self):
        out = run_workflow("comparative", leaks=2)
        self.assertIn("failed for judging", out["error"])
        self.assertTrue(any("still names products" in m for m in out["logs"]))
        labels = [c["label"] for c in out["calls"]]
        self.assertNotIn("judge folders", labels)
        self.assertFalse(any(l in labels for l in BLIND_JUDGES))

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
