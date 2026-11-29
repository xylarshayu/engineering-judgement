import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "engineering-judgement", "scripts", "check_run.py")
sys.path.insert(0, os.path.dirname(SCRIPT))

import check_run  # noqa: E402

RENDERER = os.environ.get("PRESENT_RENDERER") or os.path.expanduser("~/.claude/skills/present/renderer/render.mjs")
HAVE_RENDERER = shutil.which("node") is not None and os.path.isfile(RENDERER)
needs_renderer = unittest.skipUnless(HAVE_RENDERER, f"node or the present renderer at {RENDERER} is missing; "
                                                    "set PRESENT_RENDERER")
TERM = "zebracorp"
STAMP = "2026-11-29T10:00:00Z"
LATER = "2026-11-29T11:00:00+00:00"
SCORECARD = ("| product | score |\n|---|---|\n| Project-A | 4 |\n\n"
             "| Engineering system | Project-A | Project-B |\n|---|---|---|\n| CI gating | 6 | 8 |\n")
PLANS = {
    "methodology": "# Methodology\n\n## How\n\nWe read and ran things.\n",
    "facts": "# Facts\n\n## Rows\n\n| label | value |\n|---|---|\n"
             '| <span title="higher is better">↑</span> Test lines per app line [script] | 1.2 |\n'
             '| <span title="lower is better">↓</span> Files over 500 lines [n/a: no tool] | n/a |\n',
    "health": "# Health\n\n## Scorecard\n\n" + SCORECARD,
}


def stub_render(plan):
    """Stands in for the renderer when it is missing: an HTML page carrying the plan text."""
    write(os.path.join(os.path.dirname(plan), "index.html"),
          f"<!doctype html><html><head><title>page</title></head><body><main>{read(plan)}</main></body></html>\n")


def render(plan, *flags):
    subprocess.run(["node", RENDERER, plan, "--lean", "--out", os.path.join(os.path.dirname(plan), "index.html"),
                    *flags], check=True, capture_output=True)


def scrub_source(html_path, plan_name):
    with open(html_path, encoding="utf-8") as f:
        html = f.read()
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(re.sub(r'"source":"[^"]*"', f'"source":"{plan_name}"', html))


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class CheckRunTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = tempfile.mkdtemp()
        run = cls.template = os.path.join(cls.base, "template")
        write(os.path.join(run, "MANIFEST.tsv"), "product\trepo\nZebraCorp\tzebra-api\nOtterWorks\totter-web\nKiteLabs\tkite-svc\n")
        write(os.path.join(run, "aggregation.md"), f"# Aggregation\n\nfixed-before-scores: {STAMP}\n")
        for name in ("score", "scorecard"):
            write(os.path.join(run, "scoring", f"{name}.json"), json.dumps({"generated_at": LATER}))
        write(os.path.join(run, "scoring", "scorecard.md"), SCORECARD)
        write(os.path.join(run, "judging", "bundle", "Project-A.md"), "Project-A has tests.\n")
        write(os.path.join(run, "private", "alias-map.json"), "{}")
        for page, text in PLANS.items():
            plan = os.path.join(run, "pages", page, "plan.md")
            write(plan, text)
            if HAVE_RENDERER:
                render(plan, "--fresh")
                scrub_source(os.path.join(run, "pages", page, "index.html"), "plan.md")
            else:
                stub_render(plan)
            write(os.path.join(run, "checks", f"{page}--check-1.md"), "# Check\n\n## Dispositions\n\n- fixed\n")
        cls.terms = os.path.join(cls.base, "terms.txt")
        write(cls.terms, f"# comment\n\n{TERM}\n")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.base, ignore_errors=True)

    def setUp(self):
        self.run_dir = os.path.join(self.base, self.id().split(".")[-1])
        shutil.copytree(self.template, self.run_dir)

    def path(self, *parts):
        return os.path.join(self.run_dir, *parts)

    def failures(self):
        return check_run.check(self.run_dir, self.terms)

    def assertFails(self, n):
        out = self.failures()
        self.assertTrue(any(f.startswith(f"check {n}:") for f in out), out)
        self.assertEqual({f.split(":")[0] for f in out}, {f"check {n}"}, out)

    def edit(self, rel, old, new):
        p = self.path(*rel.split("/"))
        text = read(p)
        self.assertIn(old, text)
        write(p, text.replace(old, new, 1))

    def test_passing_run(self):
        self.assertEqual(self.failures(), [])

    def test_cli_exit_codes(self):
        run = lambda: subprocess.run([sys.executable, SCRIPT, self.run_dir, "--terms", self.terms],
                                     capture_output=True, text=True)
        self.assertEqual(run().returncode, 0)
        os.remove(self.path("MANIFEST.tsv"))
        r = run()
        self.assertEqual(r.returncode, 1)
        self.assertIn("check 1:", r.stdout)

    def test_manifest_without_rows(self):
        write(self.path("MANIFEST.tsv"), "product\trepo\n")
        self.assertIn("check 1: MANIFEST.tsv has no product rows", self.failures())

    def test_scores_before_rules(self):
        write(self.path("aggregation.md"), "fixed-before-scores: 2026-11-29T12:00:00Z\n")
        out = self.failures()
        self.assertTrue(any(f.startswith("check 2:") and "score.json" in f for f in out), out)

    def test_stamp_ignores_prose_and_placeholder(self):
        write(self.path("aggregation.md"), "# Aggregation\n\nThe last line of the copy is `fixed-before-scores: <time>`.\n"
              f"\nfixed-before-scores: <time>\n\nfixed-before-scores: {STAMP}\n")
        self.assertEqual(self.failures(), [])

    def test_last_valid_stamp_wins(self):
        write(self.path("aggregation.md"), f"fixed-before-scores: 2026-11-29T12:00:00Z\n\nfixed-before-scores: {STAMP}\n")
        self.assertEqual(self.failures(), [])

    def test_missing_aggregation(self):
        os.remove(self.path("aggregation.md"))
        self.assertFails(2)

    def test_aggregation_without_stamp(self):
        write(self.path("aggregation.md"), "# Aggregation\n")
        self.assertFails(2)

    def test_unparseable_stamp(self):
        write(self.path("aggregation.md"), "fixed-before-scores: yesterday\n")
        self.assertFails(2)

    def test_scoring_without_generated_at(self):
        write(self.path("scoring", "matrices.json"), "{}")
        out = self.failures()
        self.assertTrue(any(f.startswith("check 2:") and "matrices.json" in f for f in out), out)

    def test_missing_page(self):
        os.remove(self.path("pages", "health", "index.html"))
        self.assertFails(3)

    def test_untagged_facts_row(self):
        self.edit("pages/facts/plan.md", " [script]", "")
        self.assertFails(4)

    def test_facts_without_direction_rows(self):
        write(self.path("pages", "facts", "plan.md"), "# Facts\n\n## Rows\n\nNo table.\n")
        self.assertIn("check 4: facts plan has no direction-marked rows", self.failures())

    def test_not_checked(self):
        self.edit("pages/methodology/plan.md", "We read", "Not Checked: we read")
        self.assertFails(5)

    def test_local_path_in_html(self):
        self.edit("pages/health/index.html", "<body", "<!-- /home/someone/x --><body")
        self.assertFails(6)

    def test_other_local_path_markers(self):
        self.edit("pages/health/index.html", "<body", "<!-- /tmp/a /var/folders/b /root/c /mnt/d --><body")
        out = self.failures()
        for marker in ("/tmp/", "/var/folders/", "/root/", "/mnt/"):
            self.assertIn(f"check 6: local path {marker!r} in pages/health/index.html", out)

    def test_json_escaped_windows_path(self):
        self.edit("pages/health/index.html", "<body", "<!-- C:\\\\Users\\\\x --><body")
        self.assertFails(6)

    def test_term_in_plan(self):
        self.edit("pages/health/plan.md", "# Health", "# Health ZebraCorp")
        self.assertFails(6)

    def test_term_in_vendored_code_ignored(self):
        self.edit("pages/health/index.html", "<body", "<script>var zebracorp = '/home/x';</script>"
                  "<style>.zebracorp{}</style><body")
        self.assertEqual(self.failures(), [])

    def test_term_in_page_text(self):
        self.edit("pages/health/index.html", "<body", "<p>ZebraCorp</p><body")
        self.assertFails(6)

    def test_term_in_json_block(self):
        self.edit("pages/health/index.html", "<body", '<script type="application/json" id="t">{"a": "ZebraCorp"}</script><body')
        self.assertFails(6)

    def test_term_reported_by_number(self):
        self.edit("pages/health/plan.md", "# Health", "# Health ZebraCorp")
        r = subprocess.run([sys.executable, SCRIPT, self.run_dir, "--terms", self.terms], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("check 6: term #3 in pages/health/plan.md", r.stdout)
        self.assertNotIn(TERM, (r.stdout + r.stderr).lower())
        write(self.path("judging", "bundle", "Project-A.md"), "zebracorp shows\n")
        self.assertIn("check 10: term #3 in bundle Project-A.md", self.failures())

    @needs_renderer
    def test_unscrubbed_source_path_is_caught(self):
        d = os.path.join(self.base, "home", "x")
        plan = os.path.join(d, "plan.md")
        write(plan, PLANS["health"])
        render(plan, "--fresh")
        self.assertIn(d, read(os.path.join(d, "index.html")))
        shutil.copy(os.path.join(d, "index.html"), self.path("pages", "health", "index.html"))
        self.assertFails(6)

    @needs_renderer
    def test_rerender_without_fresh(self):
        d = self.path("pages", "health")
        plan = os.path.join(d, "plan.md")
        write(plan, PLANS["health"] + "\nAn edit.\n")
        render(plan)
        scrub_source(os.path.join(d, "index.html"), "plan.md")
        self.assertFails(7)

    def test_missing_dispositions(self):
        write(self.path("checks", "facts--check-1.md"), "# Check\n\nno section\n")
        self.assertFails(8)

    def test_page_without_check(self):
        os.remove(self.path("checks", "health--check-1.md"))
        self.assertFails(8)

    def test_scorecard_line_missing_from_plan(self):
        self.edit("scoring/scorecard.md", "| Project-A | 4 |", "| Project-A | 5 |")
        self.assertFails(9)

    def test_transposed_dimension_cell(self):
        self.edit("pages/health/plan.md", "| CI gating | 6 | 8 |", "| CI gating | 8 | 6 |")
        self.assertIn("check 9: scorecard line not in health plan: | CI gating | 6 | 8 |", self.failures())
        self.assertFails(9)

    def test_scorecard_without_table(self):
        write(self.path("scoring", "scorecard.md"), "no table here\n")
        self.assertFails(9)

    def test_term_in_bundle(self):
        write(self.path("judging", "bundle", "Project-A.md"), "ZEBRACORP shows\n")
        self.assertFails(10)

    def test_product_in_bundle_file_name(self):
        write(self.path("judging", "bundle", "zebra-corp.md"), "text\n")
        out = check_run.check(self.run_dir)
        self.assertTrue(any(f.startswith("check 10:") for f in out), out)

    def test_product_joined_by_underscore_in_bundle(self):
        write(self.path("judging", "bundle", "Project-A.md"), "OTTERWORKS_API_KEY is set\n")
        self.assertIn("check 10: product 'otterworks' in bundle Project-A.md", check_run.check(self.run_dir))

    def test_empty_bundle(self):
        os.remove(self.path("judging", "bundle", "Project-A.md"))
        self.assertFails(10)

    def test_solo_run_needs_no_bundle(self):
        write(self.path("MANIFEST.tsv"), "product\trepo\nZebraCorp\tzebra-api\n")
        shutil.rmtree(self.path("judging"))
        self.assertEqual([f for f in check_run.check(self.run_dir) if f.startswith("check 10:")], [])

    def test_two_product_run_needs_no_bundle(self):
        write(self.path("MANIFEST.tsv"), "product\trepo\nZebraCorp\tzebra-api\nOtterWorks\totter-web\n")
        shutil.rmtree(self.path("judging"))
        self.assertEqual([f for f in check_run.check(self.run_dir) if f.startswith("check 10:")], [])

    def test_alias_map_under_judging(self):
        write(self.path("judging", "alias-map.json"), "{}")
        self.assertFails(10)

    def test_clean_targets_pass(self):
        write(self.path("runs", "ZebraCorp--zebra-api.json"), json.dumps({"git_status_after": ""}))
        write(self.path("runs", "OtterWorks--otter-web.json"), json.dumps({"runs": []}))
        self.assertEqual(self.failures(), [])

    def test_dirty_target_after_run(self):
        write(self.path("runs", "ZebraCorp--zebra-api.json"), json.dumps({"git_status_after": " M src/a.ts\n"}))
        self.assertIn("check 11: runs/ZebraCorp--zebra-api.json git_status_after is not clean", self.failures())
        self.assertFails(11)


if __name__ == "__main__":
    unittest.main()
