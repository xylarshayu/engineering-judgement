import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "engineering-judgement", "scripts", "scorecard.py")
sys.path.insert(0, os.path.dirname(SCRIPT))

import scorecard  # noqa: E402


def cell(v, p="A", d="x"):
    return {p: {d: v}}


def matrices(eng_v, eng_j, des_v, des_j):
    return {"engineering": {"verifier": cell(eng_v), "judges": [cell(j) for j in eng_j]},
            "design": {"verifier": cell(des_v), "judges": [cell(j) for j in des_j]}}


def read(path):
    with open(path) as f:
        return f.read()


def cli(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)


class ScorecardTests(unittest.TestCase):
    def test_engineering_median(self):
        r = scorecard.aggregate(matrices(8, [6, 7], 5, [5]))
        self.assertEqual(r["engineering"]["A"]["x"], 7)

    def test_design_mean_rounds_half(self):
        self.assertEqual(scorecard.aggregate(matrices(7, [7, 7], 7, [8]))["design"]["A"]["x"], 7.5)
        self.assertEqual(scorecard.aggregate(matrices(7, [7, 7], 7, [7.6]))["design"]["A"]["x"], 7.5)
        self.assertEqual(scorecard.aggregate(matrices(7, [7, 7], 7, [7.9]))["design"]["A"]["x"], 7.5)
        self.assertEqual(scorecard.aggregate(matrices(7, [7, 7], 7, [8.2]))["design"]["A"]["x"], 7.5)
        self.assertEqual(scorecard.aggregate(matrices(7, [7, 7], 8, [8]))["design"]["A"]["x"], 8)

    def test_combined(self):
        m = scorecard.aggregate(matrices(6, [6, 6], 7, [7]))["means"]["A"]
        self.assertEqual(m, {"engineering": 6.0, "design": 7.0, "combined": 6.5})

    def test_table_rounds_once(self):
        eng = {f"d{i}": 4 if i < 2 else 3 for i in range(13)}
        self.assertEqual(sum(eng.values()), 41)
        m = {"engineering": {"verifier": {"A": eng}, "judges": [{"A": eng}, {"A": eng}]},
             "design": {"verifier": {"A": {"x": 3}}, "judges": [{"A": {"x": 3}}]}}
        self.assertIn("| A | 3.2 | 3.0 | 3.1 |", scorecard.to_markdown(scorecard.aggregate(m)))
        with tempfile.TemporaryDirectory() as d:
            mp, out, md = (os.path.join(d, n) for n in ("m.json", "s.json", "s.md"))
            with open(mp, "w") as f:
                json.dump(m, f)
            self.assertEqual(cli(mp, "--out", out, "--md", md).returncode, 0)
            self.assertEqual(json.loads(read(out))["means"]["A"], {"engineering": 3.15, "design": 3.0, "combined": 3.08})
            self.assertIn("| A | 3.2 | 3.0 | 3.1 |", read(md))

    def test_disagreement_listed(self):
        r = scorecard.aggregate(matrices(5, [8, 6], 7, [7]))
        self.assertEqual(r["disagreements"], [{"pass": "engineering", "product": "A", "dim": "x", "spread": 3}])
        self.assertEqual(scorecard.aggregate(matrices(5, [6, 6], 7, [8]))["disagreements"], [])

    def test_missing_cell_names_pass_product_dimension(self):
        m = matrices(5, [5, 5], 7, [7])
        m["design"]["judges"][0] = {"A": {}}
        with self.assertRaisesRegex(ValueError, "pass design, product A, dimension x"):
            scorecard.aggregate(m)
        m = matrices(5, [5, 5], 7, [7])
        m["engineering"]["judges"][1] = {}
        with self.assertRaisesRegex(ValueError, "pass engineering, product A, dimension x"):
            scorecard.aggregate(m)

    def test_markdown_sorted_single_table(self):
        res = {"means": {"B": {"engineering": 5, "design": 5, "combined": 5},
                         "C": {"engineering": 8, "design": 7, "combined": 7.5},
                         "A": {"engineering": 5, "design": 5, "combined": 5}}}
        lines = scorecard.to_markdown(res).splitlines()
        table = [l for l in lines if l.startswith("|")]
        self.assertEqual(table[0], "| Product | Engineering | Design | Combined |")
        self.assertEqual([l.split(" | ")[0] for l in table[2:]], ["| C", "| A", "| B"])
        self.assertIn("| C | 8.0 | 7.0 | 7.5 |", table)
        self.assertEqual(len([l for l in lines if l.strip() and not l.startswith("|")]), 1)

    def test_cli_writes_outputs_and_fails_on_gap(self):
        with tempfile.TemporaryDirectory() as d:
            mp = os.path.join(d, "m.json")
            out, md = os.path.join(d, "s.json"), os.path.join(d, "s.md")
            with open(mp, "w") as f:
                json.dump(matrices(6, [6, 6], 7, [7]), f)
            self.assertEqual(cli(mp, "--out", out, "--md", md).returncode, 0)
            data = json.loads(read(out))
            self.assertIn("generated_at", data)
            self.assertEqual(data["means"]["A"]["combined"], 6.5)
            self.assertIn("| A | 6.0 | 7.0 | 6.5 |", read(md))
            bad = matrices(6, [6, 6], 7, [7])
            bad["engineering"]["judges"][0] = {"A": {}}
            with open(mp, "w") as f:
                json.dump(bad, f)
            r = cli(mp, "--out", out, "--md", md)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("pass engineering, product A, dimension x", r.stderr)

    def test_init_rules_stamps_and_refuses_second_run(self):
        with tempfile.TemporaryDirectory() as run:
            self.assertEqual(cli("init-rules", run).returncode, 0)
            last = read(os.path.join(run, "aggregation.md")).splitlines()[-1]
            self.assertTrue(last.startswith("fixed-before-scores: "))
            stamp = last.split(": ", 1)[1]
            self.assertTrue(stamp.endswith("Z"))
            datetime.fromisoformat(stamp.replace("Z", "+00:00"))
            before = read(os.path.join(run, "aggregation.md"))
            r = cli("init-rules", run)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("already exists", r.stderr)
            self.assertEqual(read(os.path.join(run, "aggregation.md")), before)

    def test_init_rules_refuses_after_scores(self):
        with tempfile.TemporaryDirectory() as run:
            os.makedirs(os.path.join(run, "scoring"))
            with open(os.path.join(run, "scoring", "verifier.json"), "w") as f:
                f.write("{}")
            r = cli("init-rules", run)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("scores already exist", r.stderr)
            self.assertFalse(os.path.exists(os.path.join(run, "aggregation.md")))


if __name__ == "__main__":
    unittest.main()
