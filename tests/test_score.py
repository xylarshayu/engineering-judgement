import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "engineering-judgement", "scripts", "score.py")
sys.path.insert(0, os.path.dirname(SCRIPT))

import score  # noqa: E402


def row(label, values, dir="up", chapter="Code", **extra):
    return {"chapter": chapter, "label": label, "dir": dir, "values": values, **extra}


def run(products, *rows):
    return score.score({"products": products, "rows": list(rows)})


class ScoreTests(unittest.TestCase):
    def test_rank_points_five_products(self):
        names = list("ABCDE")
        r = run(names, row("x", dict(zip(names, [1, 2, 2, 3, 4]))))
        self.assertEqual(r["mode"], "comparative")
        self.assertEqual(r["used"][0]["points"], dict(zip(names, [0, 1.5, 1.5, 3, 4])))

    def test_down_direction_lower_wins(self):
        r = run(list("ABC"), row("x", {"A": 1, "B": 2, "C": 3}, dir="down"))
        self.assertEqual(r["used"][0]["points"], {"A": 2, "B": 1, "C": 0})

    def test_chapter_scaling_five_products(self):
        names = list("ABCDE")
        r = run(names, row("x", dict(zip(names, [1, 2, 3, 4, 5]))))
        self.assertEqual(r["chapters"]["Code"]["E"], 10.0)
        self.assertEqual(r["chapters"]["Code"]["A"], 0.0)

    def test_chapter_scaling_three_products(self):
        r = run(list("ABC"), row("x", {"A": 3, "B": 2, "C": 1}))
        self.assertEqual(r["chapters"]["Code"], {"A": 10.0, "B": 5.0, "C": 0.0})
        self.assertEqual(r["overall"], {"A": 10.0, "B": 5.0, "C": 0.0})

    def test_overall_is_mean_of_chapters_and_empty_chapter_left_out(self):
        r = run(list("ABC"),
                row("x", {"A": 3, "B": 2, "C": 1}, chapter="One"),
                row("y", {"A": 1, "B": 2, "C": 3}, chapter="Two"),
                row("z", {"A": 1, "B": 1, "C": 1}, chapter="Three"))
        self.assertEqual(set(r["chapters"]), {"One", "Two"})
        self.assertEqual(r["overall"], {"A": 5.0, "B": 5.0, "C": 5.0})
        self.assertEqual(r["dropped"], [{"label": "z", "reason": "all tie"}])

    def test_row_dropped_when_any_product_na(self):
        r = run(list("ABC"), row("x", {"A": 1, "B": None, "C": None}))
        self.assertEqual(r["used"], [])
        self.assertEqual(r["dropped"], [{"label": "x", "reason": "n/a for B, C"}])
        self.assertEqual(r["chapters"], {})

    def test_all_tie_dropped(self):
        r = run(list("ABC"), row("x", {"A": 2, "B": 2, "C": 2}))
        self.assertEqual(r["dropped"], [{"label": "x", "reason": "all tie"}])

    def test_exclude_reason_kept(self):
        r = run(list("ABC"), row("x", {"A": 1, "B": None, "C": 3}, exclude="not comparable"))
        self.assertEqual(r["dropped"], [{"label": "x", "reason": "not comparable"}])

    def test_solo_two_products(self):
        th = {"meets": 10, "partial": 5}
        r = run(["A", "B"],
                row("up", {"A": 12, "B": 6}, threshold=th),
                row("down", {"A": 3, "B": 12}, dir="down", threshold={"meets": 4, "partial": 8}),
                row("tie", {"A": 1, "B": 1}, threshold={"meets": 1, "partial": 0}))
        self.assertEqual(r["mode"], "solo")
        self.assertEqual([u["points"] for u in r["used"]],
                         [{"A": 1, "B": 0.5}, {"A": 1, "B": 0}, {"A": 1, "B": 1}])
        self.assertEqual(r["chapters"]["Code"], {"A": 10.0, "B": 5.0})

    def test_solo_row_without_threshold(self):
        r = run(["A"], row("x", {"A": 1}))
        self.assertEqual(r["dropped"], [{"label": "x", "reason": "no threshold"}])
        self.assertEqual(r["used"], [])

    def test_unknown_dir_rejected(self):
        for d in ("neutral", None, "Up"):
            with self.subTest(dir=d), self.assertRaisesRegex(SystemExit, "row 'x' has dir"):
                run(list("ABC"), row("x", {"A": 1, "B": 2, "C": 3}, dir=d))

    def test_markdown_formats_raw_value_once(self):
        th = {"meets": 1, "partial": 0.5}
        values = [1] * 37 + [0.5] + [0] * 23
        r = run(["A"], *[row(f"r{i}", {"A": v}, threshold=th) for i, v in enumerate(values)])
        self.assertAlmostEqual(r["chapters"]["Code"]["A"], 37.5 / 61 * 10)
        self.assertIn("| Code | 6.1 |", score.to_markdown(r, ["A"]))
        self.assertEqual(score.rounded(r)["chapters"]["Code"]["A"], 6.15)


PLAN = """# Facts

| Row | Alpha | Beta | Gamma |
|---|---|---|---|
| <span title="more is better">↑</span> Tests per line | 0.2 | **0.5** | 0.5 |
| <span title="less is better">↓</span> Logs per 1,000 lines | **3** | 9 | 7 |
| <span title="fewer is better">↓</span> Tied row | **4** | 4 | 4 |
| <span title="neutral, context only">◦</span> Context row | **x** | y | z |
"""


class BoldTests(unittest.TestCase):
    def rows(self):
        return {"products": ["Alpha", "Beta", "Gamma"], "rows": [
            row("Tests per line", {"Alpha": 0.2, "Beta": 0.5, "Gamma": 0.5}),
            row("Logs per 1,000 lines", {"Alpha": 3, "Beta": 9, "Gamma": 7}, dir="down"),
            row("Tied row", {"Alpha": 4, "Beta": 4, "Gamma": 4}, dir="down"),
        ]}

    def test_bold_recomputed(self):
        stale = PLAN.replace("| 0.2 |", "| **0.2** |").replace("**0.5** | 0.5", "0.5 | 0.5")
        out = score.bold(stale, score.score(self.rows()), self.rows()["products"])
        self.assertEqual(out, """# Facts

| Row | Alpha | Beta | Gamma |
|---|---|---|---|
| <span title="more is better">↑</span> Tests per line | 0.2 | **0.5** | **0.5** |
| <span title="less is better">↓</span> Logs per 1,000 lines | **3** | 9 | 7 |
| <span title="fewer is better">↓</span> Tied row | 4 | 4 | 4 |
| <span title="neutral, context only">◦</span> Context row | x | y | z |
""")

    def test_solo_bolds_meets_cells(self):
        rows = {"products": ["Alpha", "Beta"], "rows": [
            row("Tests per line", {"Alpha": 0.2, "Beta": 0.5}, threshold={"meets": 0.4, "partial": 0.1})]}
        plan = ("| Row | Alpha | Beta |\n|---|---|---|\n"
                '| <span title="d">↑</span> Tests per line | 0.2 | 0.5 |\n')
        out = score.bold(plan, score.score(rows), rows["products"])
        self.assertIn("Tests per line | 0.2 | **0.5** |", out)

    def test_label_with_suffix_and_prefix_collision(self):
        rows = {"products": ["Alpha", "Beta", "Gamma"], "rows": [
            row("Typecheck", {"Alpha": 2, "Beta": 1, "Gamma": 0}),
            row("Lint errors", {"Alpha": 1, "Beta": 2, "Gamma": 3}, dir="down"),
            row("Lint errors in CI", {"Alpha": 3, "Beta": 2, "Gamma": 1}, dir="down")]}
        plan = ("| Row | Alpha | Beta | Gamma |\n|---|---|---|---|\n"
                '| <span title="d">↑</span> Typecheck [ran] | 2 | 1 | 0 |\n'
                '| <span title="d">↓</span> Lint errors in CI | 3 | 2 | 1 |\n'
                '| <span title="d">↓</span> Lint errors | 1 | 2 | 3 |\n')
        out = score.bold(plan, score.score(rows), rows["products"])
        self.assertIn("Typecheck [ran] | **2** | 1 | 0 |", out)
        self.assertIn("Lint errors in CI | 3 | 2 | **1** |", out)
        self.assertIn("Lint errors | **1** | 2 | 3 |", out)

    def test_pipes_in_code_and_escaped_do_not_shift_columns(self):
        rows = {"products": ["Alpha", "Beta", "Gamma"], "rows": [
            row("Pipes `a|b` and \\|", {"Alpha": 1, "Beta": 2, "Gamma": 3})]}
        plan = ("| Row | Alpha | Beta | Gamma |\n|---|---|---|---|\n"
                '| <span title="d">↑</span> Pipes `a|b` and \\| | 1 | 2 | 3 |\n')
        out = score.bold(plan, score.score(rows), rows["products"])
        self.assertTrue(out.rstrip().endswith("| 1 | 2 | **3** |"))

    def test_cell_count_mismatch_fails(self):
        plan = PLAN.replace("Tests per line | 0.2 |", "Tests per line | 0.2 | 9 |")
        with self.assertRaisesRegex(SystemExit, "Tests per line"):
            score.bold(plan, score.score(self.rows()), self.rows()["products"])

    def test_unbold_only_whole_cell_wrapper(self):
        plan = PLAN.replace("| **x** |", "| **a** and **b** |")
        out = score.bold(plan, score.score(self.rows()), self.rows()["products"])
        self.assertIn("| **a** and **b** |", out)

    def test_label_ambiguity_fails(self):
        plan = PLAN + '| <span title="d">↑</span> Tests per line | 1 | 2 | 3 |\n'
        with self.assertRaisesRegex(SystemExit, "Tests per line"):
            score.bold(plan, score.score(self.rows()), self.rows()["products"])

    def test_missing_label_fails(self):
        plan = PLAN.replace("Tests per line", "Other")
        with self.assertRaisesRegex(SystemExit, "Tests per line"):
            score.bold(plan, score.score(self.rows()), self.rows()["products"])

    def test_bare_arrow_is_not_a_facts_row(self):
        plan = PLAN.replace('<span title="more is better">↑</span> Tests per line', "↑ Tests per line")
        with self.assertRaisesRegex(SystemExit, "label 'Tests per line' matches 0 rows"):
            score.bold(plan, score.score(self.rows()), self.rows()["products"])

    def test_header_missing_product_fails(self):
        plan = PLAN.replace("Gamma", "Delta")
        with self.assertRaisesRegex(SystemExit, "Tests per line"):
            score.bold(plan, score.score(self.rows()), self.rows()["products"])


class CliTests(unittest.TestCase):
    def test_cli_writes_json_md_and_bolds(self):
        rows = BoldTests().rows()
        with tempfile.TemporaryDirectory() as d:
            paths = {n: os.path.join(d, n) for n in ("rows.json", "score.json", "score.md", "plan.md")}
            with open(paths["rows.json"], "w") as f:
                json.dump(rows, f)
            with open(paths["plan.md"], "w") as f:
                f.write(PLAN)
            p = subprocess.run([sys.executable, SCRIPT, paths["rows.json"], "--out", paths["score.json"],
                                "--md", paths["score.md"], "--bold", paths["plan.md"]],
                               capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            with open(paths["score.json"]) as f:
                out = json.load(f)
            self.assertIn("generated_at", out)
            self.assertEqual(out["overall"], {"Alpha": 5.0, "Beta": 3.75, "Gamma": 6.25})
            with open(paths["score.md"]) as f:
                md = f.read()
            self.assertIn("| Alpha | Beta | Gamma |", md)
            self.assertIn("| Tied row | all tie |", md)
            with open(paths["plan.md"]) as f:
                self.assertIn("Tests per line | 0.2 | **0.5** | **0.5** |", f.read())

    def test_cli_ambiguity_exits_nonzero_naming_label(self):
        with tempfile.TemporaryDirectory() as d:
            rows_p, plan_p = os.path.join(d, "rows.json"), os.path.join(d, "plan.md")
            with open(rows_p, "w") as f:
                json.dump(BoldTests().rows(), f)
            with open(plan_p, "w") as f:
                f.write(PLAN + '| <span title="d">↑</span> Tests per line | 1 | 2 | 3 |\n')
            p = subprocess.run([sys.executable, SCRIPT, rows_p, "--out", os.path.join(d, "s.json"),
                                "--bold", plan_p], capture_output=True, text=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("Tests per line", p.stderr)


if __name__ == "__main__":
    unittest.main()


class SplitCellsEdges(unittest.TestCase):
    def test_outer_pipes_optional(self):
        self.assertEqual([c.strip() for c in score.split_cells("| a | b")], ["a", "b"])
        self.assertEqual([c.strip() for c in score.split_cells("a | b |")], ["a", "b"])
        self.assertEqual([c.strip() for c in score.split_cells("| a | b |")], ["a", "b"])
