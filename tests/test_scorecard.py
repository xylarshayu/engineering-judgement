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


def matrices(eng_v, eng_j, des_v, des_j, eng_dim="x", des_dim="x"):
    """One product A; pass real dimension keys when the markdown is rendered."""
    return {"engineering": {"verifier": cell(eng_v, d=eng_dim), "judges": [cell(j, d=eng_dim) for j in eng_j]},
            "design": {"verifier": cell(des_v, d=des_dim), "judges": [cell(j, d=des_dim) for j in des_j]}}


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
        eng = {d: 4 if i < 2 else 3 for i, d in enumerate(scorecard.LABELS["engineering"])}
        self.assertEqual(sum(eng.values()), 41)
        m = {"engineering": {"verifier": {"A": eng}, "judges": [{"A": eng}, {"A": eng}]},
             "design": {"verifier": {"A": {"tech_debt": 3}}, "judges": [{"A": {"tech_debt": 3}}]}}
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

    def test_markdown_sorted_means_table(self):
        res = {"means": {"B": {"engineering": 5, "design": 5, "combined": 5},
                         "C": {"engineering": 8, "design": 7, "combined": 7.5},
                         "A": {"engineering": 5, "design": 5, "combined": 5}},
               "engineering": {p: {"ci_gating": 5} for p in "ABC"}, "design": {p: {"tech_debt": 5} for p in "ABC"}}
        lines = scorecard.to_markdown(res).splitlines()
        means = lines[lines.index("| Product | Engineering | Design | Combined |"):]
        means = means[:means.index("")]
        self.assertEqual([l.split(" | ")[0] for l in means[2:]], ["| C", "| A", "| B"])
        self.assertIn("| C | 8.0 | 7.0 | 7.5 |", means)
        self.assertEqual(len([l for l in lines if l.strip() and not l.startswith("|")]), 1)

    def test_solo_sorted_by_name(self):
        def two(d):
            return {"Zed": {d: 9}, "Amp": {d: 3}}
        m = {"engineering": {"verifier": two("ci_gating"), "judges": [two("ci_gating")]},
             "design": {"verifier": two("tech_debt"), "judges": [two("tech_debt")]}}
        md = scorecard.to_markdown(scorecard.aggregate(m))
        rows = [l for l in md.splitlines() if l.startswith("| Amp") or l.startswith("| Zed")]
        self.assertEqual(rows[:2], ["| Amp | 3.0 | 3.0 | 3.0 |", "| Zed | 9.0 | 9.0 | 9.0 |"])

    def test_per_dimension_tables(self):
        eng = {d: 6 for d in scorecard.LABELS["engineering"]}
        des = {d: 7 for d in scorecard.LABELS["design"]}
        m = {"engineering": {"verifier": {"B": {**eng, "ci_gating": 8}, "A": eng},
                             "judges": [{"B": {**eng, "ci_gating": 9}, "A": eng}, {"B": eng, "A": eng}]},
             "design": {"verifier": {"B": des, "A": {**des, "tech_debt": 6}}, "judges": [{"B": des, "A": des}]}}
        lines = scorecard.to_markdown(scorecard.aggregate(m)).splitlines()
        eng_at = lines.index("| Engineering system | A | B |")
        self.assertEqual(lines[eng_at + 2], "| Codebase maturity | 6 | 6 |")
        self.assertEqual([l.split(" | ")[0][2:] for l in lines[eng_at + 2:eng_at + 15]],
                         list(scorecard.LABELS["engineering"].values()))
        self.assertIn("| CI gating | 6 | 8 |", lines)
        des_at = lines.index("| Design | A | B |")
        self.assertEqual(lines[des_at + 1], "|---|---|---|")
        self.assertEqual(len(lines), des_at + 10)
        self.assertIn("| Tech debt (10 = little) | 6.5 | 7.0 |", lines)

    def test_unknown_dimension_fails(self):
        with self.assertRaisesRegex(ValueError, "unknown design dimension: x"):
            scorecard.to_markdown(scorecard.aggregate(matrices(6, [6, 6], 7, [7], eng_dim="ci_gating")))

    def test_cli_writes_outputs_and_fails_on_gap(self):
        with tempfile.TemporaryDirectory() as d:
            mp = os.path.join(d, "m.json")
            out, md = os.path.join(d, "s.json"), os.path.join(d, "s.md")
            good = matrices(6, [6, 6], 7, [7], eng_dim="ci_gating", des_dim="tech_debt")
            with open(mp, "w") as f:
                json.dump(good, f)
            self.assertEqual(cli(mp, "--out", out, "--md", md).returncode, 0)
            data = json.loads(read(out))
            self.assertIn("generated_at", data)
            self.assertEqual(data["means"]["A"]["combined"], 6.5)
            self.assertIn("| A | 6.0 | 7.0 | 6.5 |", read(md))
            self.assertIn("| CI gating | 6 |", read(md))
            self.assertIn("| Tech debt (10 = little) | 7.0 |", read(md))
            good["engineering"]["judges"][0] = {"A": {}}
            with open(mp, "w") as f:
                json.dump(good, f)
            r = cli(mp, "--out", out, "--md", md)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("pass engineering, product A, dimension ci_gating", r.stderr)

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

    def test_init_rules_refuses_after_reports(self):
        with tempfile.TemporaryDirectory() as run:
            os.makedirs(os.path.join(run, "reports", "engineering"))
            with open(os.path.join(run, "reports", "engineering", "a--arch.md"), "w") as f:
                f.write("# report\n")
            r = cli("init-rules", run)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("reports/ already holds files", r.stderr)
            self.assertFalse(os.path.exists(os.path.join(run, "aggregation.md")))

    def test_init_rules_refuses_after_judging(self):
        with tempfile.TemporaryDirectory() as run:
            os.makedirs(os.path.join(run, "judging", "scores"))
            with open(os.path.join(run, "judging", "scores", "engineering-judge-1.md"), "w") as f:
                f.write("# scores\n")
            r = cli("init-rules", run)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("judging/ already holds files", r.stderr)
            self.assertFalse(os.path.exists(os.path.join(run, "aggregation.md")))

    def test_init_rules_allows_empty_folders(self):
        with tempfile.TemporaryDirectory() as run:
            os.makedirs(os.path.join(run, "reports", "engineering"))
            os.makedirs(os.path.join(run, "judging"))
            self.assertEqual(cli("init-rules", run).returncode, 0)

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
