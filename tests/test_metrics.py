import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from tests.fixtures.build import FILES, build

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "skills", "engineering-judgement", "scripts")
sys.path.insert(0, SCRIPTS)

import manifest  # noqa: E402
import metrics  # noqa: E402
import typesafety  # noqa: E402

FORBIDDEN = {"author", "authors", "contributors", "committer"}


def tree_hash(root):
    h = hashlib.sha256()
    for dp, dns, fns in os.walk(root):
        dns.sort()
        for f in sorted(fns):
            p = os.path.join(dp, f)
            h.update(os.path.relpath(p, root).encode())
            with open(p, "rb") as fh:
                h.update(fh.read())
    return h.hexdigest()


def keys(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from keys(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from keys(v)


class MetricsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = os.path.join(cls.tmp.name, "root")
        os.makedirs(cls.root)
        build(cls.root)
        cls.run_dir = os.path.join(cls.tmp.name, "run")
        os.makedirs(cls.run_dir)
        cls.tsv = os.path.join(cls.run_dir, "MANIFEST.tsv")
        subprocess.run([sys.executable, os.path.join(SCRIPTS, "manifest.py"), cls.root, "--out", cls.tsv], check=True)
        cls.before = tree_hash(cls.root)
        cls.out = os.path.join(cls.run_dir, "metrics")
        subprocess.run([sys.executable, os.path.join(SCRIPTS, "metrics.py"), cls.root, "--manifest", cls.tsv,
                        "--out", cls.out], check=True)
        cls.after = tree_hash(cls.root)
        with open(os.path.join(cls.out, "metrics.json")) as f:
            cls.data = json.load(f)
        with open(os.path.join(cls.out, "metrics-summary.md")) as f:
            cls.summary = f.read()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def repo(self, product, name):
        return self.data["repos"][product][name]

    def test_counts_ts_app_and_test_lines(self):
        r = self.repo("ledgerly", "api")
        self.assertEqual(r["loc"]["app"], 5)
        self.assertEqual(r["loc"]["test"], 7)
        fixture = FILES["ledgerly/api"]["src/ledger.test.ts"]
        self.assertEqual(r["tests"]["test_cases"], len(re.findall(r"\b(?:it|test)\(", fixture)))
        self.assertEqual(r["tests"]["test_cases"], 2)
        self.assertEqual(r["tests"]["assertions"], 2)
        self.assertEqual(r["tests"]["test_files"], 1)
        self.assertEqual(r["languages"], {".ts": 12})
        self.assertEqual(r["app_languages"], {".ts": 5})
        self.assertEqual((r["ci"]["github_workflows"], r["ci"]["other_ci_files"]), (1, 0))

    def test_ts_signals(self):
        r = self.repo("tallyhub", "app")
        self.assertEqual(r["signals_per_1000"]["console_log"], round(1000 / 6, 2))
        self.assertIsNone(r["signals_reason"])

    def test_python_repo_counts_tests_not_signals(self):
        r = self.repo("parcelpoint", "service")
        fixture = FILES["parcelpoint/service"]["tests/test_parcel.py"]
        self.assertEqual(r["tests"]["test_cases"], len(re.findall(r"def test_", fixture)))
        self.assertEqual(r["tests"]["test_cases"], 2)
        self.assertEqual(r["tests"]["assertions"], 2)
        self.assertIsNone(r["signals_per_1000"])
        self.assertEqual(r["signals_reason"], "no TS/JS source lines")
        self.assertIn("signals_per_1000: no TS/JS source lines", r["notes"])

    def test_empty_repo(self):
        r = self.repo("ledgerly", "empty")
        self.assertEqual(r["loc"]["app"], 0)
        self.assertEqual(r["tests"]["test_cases"], 0)
        self.assertEqual(r["tests"]["assertions"], 0)
        self.assertEqual(r["files_app"], 0)

    def test_non_git_dir_has_null_churn_and_note(self):
        r = self.repo("tallyhub", "scratch")
        self.assertIsNone(r["churn_90d_top"])
        self.assertIn("churn_90d_top: not a git repo", r["notes"])
        self.assertEqual(self.repo("ledgerly", "api")["churn_90d_top"][0][1], 1)

    def test_other_language_gets_null_tests_with_reason(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "Main.java"), "w") as f:
                f.write("class Main {}\n")
            r = metrics.analyze_repo(d)
        self.assertIsNone(r["tests"]["test_cases"])
        self.assertIsNone(r["tests"]["assertions"])
        self.assertEqual(r["tests"]["reason"], "no counter for .java")

    def test_js_case_forms_and_loc_comments(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "a.test.js"), "w") as f:
                f.write("it.only('a', () => {});\ntest.each([1])('b', () => {});\nit.each([[1]])('c', () => {});\n"
                        "/* test('x') */\n// it('y')\nre.test('z');\nexpect(1);\n")
            r = metrics.analyze_repo(d)
        self.assertEqual(r["tests"]["test_cases"], 3)
        self.assertEqual(r["tests"]["assertions"], 1)
        self.assertEqual(r["loc"]["test"], 5)

    def analyze_files(self, files, **kw):
        with tempfile.TemporaryDirectory() as d:
            for rel, text in files.items():
                os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
                with open(os.path.join(d, rel), "w") as f:
                    f.write(text)
            return metrics.analyze_repo(d, **kw)

    def test_comment_rules_are_per_language(self):
        r = self.analyze_files({
            "a.css": "#id { color: red }\n* { margin: 0 }\n/* c */\n",
            "b.ts": "class A {\n  #priv = 1;\n}\n# not a comment in ts\n",
            "c.py": "# comment\nx = 1\n",
        })
        self.assertEqual(r["loc"]["style"], 2)
        self.assertEqual(r["loc"]["app"], 5)

    def test_url_is_code_not_commented_code(self):
        r = self.analyze_files({"app.ts": 'const url = "http://x";\n'})
        self.assertEqual(r["loc"]["app"], 1)
        self.assertEqual(r["signals_per_1000"]["commented_code"], 0)

    def test_similar_names_classify_as_app(self):
        r = self.analyze_files({"src/testing-utils.ts": "export const a = 1;\n", "latest.ts": "export const b = 2;\n",
                                "src/Latest.cs": "class Latest {}\n", "src/Contests.cs": "class Contests {}\n"})
        self.assertEqual((r["loc"]["app"], r["loc"]["test"], r["files_app"]), (4, 0, 4))

    def test_go_test_files(self):
        r = self.analyze_files({"pkg/ledger/ledger.go": "package ledger\n",
                                "pkg/ledger/ledger_test.go": "package ledger\n"})
        self.assertEqual((r["loc"]["app"], r["loc"]["test"], r["tests"]["test_files"]), (1, 1, 1))

    def test_dotnet_test_files(self):
        r = self.analyze_files({"src/Billing/Invoice.cs": "class Invoice {}\n",
                                "src/Billing/InvoiceTests.cs": "class InvoiceTests {}\n",
                                "src/Billing/LedgerTest.cs": "class LedgerTest {}\n"})
        self.assertEqual((r["loc"]["app"], r["tests"]["test_files"]), (1, 2))

    def test_dotnet_test_project_folder(self):
        r = self.analyze_files({"src/Billing/Invoice.cs": "class Invoice {}\n",
                                "src/Billing.Tests/Helpers.cs": "class Helpers {}\n",
                                "src/Billing.Test/Fakes.cs": "class Fakes {}\n"})
        self.assertEqual((r["loc"]["app"], r["tests"]["test_files"]), (1, 2))

    def test_ruby_spec_files(self):
        r = self.analyze_files({"app/models/user.rb": "# a comment\nclass User\nend\n",
                                "app/models/user_spec.rb": "describe User do\nend\n"})
        self.assertEqual((r["loc"]["app"], r["loc"]["test"], r["tests"]["test_files"]), (2, 2, 1))

    def test_other_languages_count_as_code(self):
        for ext in (".rb", ".rs", ".php", ".swift", ".scala", ".c", ".cc", ".cpp", ".h", ".hpp"):
            with self.subTest(ext=ext):
                r = self.analyze_files({f"src/main{ext}": "x = 1;\n"})
                self.assertEqual((r["loc"]["app"], r["languages"]), (1, {ext: 1}))
                self.assertNotIn("loc: no counted code", r["notes"])

    def test_no_counted_code_note(self):
        r = self.analyze_files({"chart/values.yaml": "replicas: 2\n", "main.tf": "resource \"x\" \"y\" {}\n"})
        self.assertEqual(r["languages"], {})
        self.assertIn("loc: no counted code", r["notes"])
        self.assertIn("loc: no counted code", self.repo("ledgerly", "empty")["notes"])
        self.assertNotIn("loc: no counted code", self.repo("ledgerly", "api")["notes"])

    def test_dangling_symlink_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "a.ts"), "w") as f:
                f.write("export const a: any = 1;\n")
            os.symlink(os.path.join(d, "missing.ts"), os.path.join(d, "b.ts"))
            r = metrics.analyze_repo(d)
            t = typesafety.analyze_ts(d)
        self.assertEqual(r["loc"]["app"], 1)
        self.assertEqual(t["counts"]["any_annotation"], 1)

    def test_gh_failures_do_not_abort(self):
        for effect in (FileNotFoundError("gh"), None):
            with mock.patch("subprocess.run") as run:
                if effect:
                    run.side_effect = effect
                else:
                    run.return_value = mock.Mock(returncode=0, stdout="not json", stderr="")
                runs, reason = metrics.gh_runs("o/r")
            self.assertIsNone(runs)
            self.assertTrue(reason.startswith("gh run list failed:"))

    def test_gh_slug_reaches_ci(self):
        with mock.patch("subprocess.run") as run:
            run.return_value = mock.Mock(returncode=0, stdout='[{"conclusion": "success"}]', stderr="")
            r = self.analyze_files({}, gh_slug="o/r")
        self.assertEqual(r["ci"]["runs"], [{"conclusion": "success"}])
        self.assertIsNone(r["ci"]["runs_reason"])

    def test_ci_runs_not_requested(self):
        r = self.repo("ledgerly", "api")
        self.assertIsNone(r["ci"]["runs"])
        self.assertEqual(r["ci"]["runs_reason"], "not requested")

    def test_totals_sum_and_skip_nulls(self):
        t = self.data["totals"]["ledgerly"]
        repos = self.data["repos"]["ledgerly"].values()
        self.assertEqual(t["loc"]["app"], sum(r["loc"]["app"] for r in repos))
        self.assertEqual(t["tests"]["test_cases"], 3)
        self.assertEqual(t["files_app"], 2)
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "Main.java"), "w") as f:
                f.write("class Main {}\n")
            java = metrics.analyze_repo(d)
        t = metrics.totals({"a": self.repo("ledgerly", "api"), "j": java})
        self.assertEqual(t["tests"]["test_cases"], 2)
        self.assertEqual(t["nulls_skipped"], ["j.tests.test_cases", "j.tests.assertions"])

    def test_summary_tables(self):
        self.assertEqual(self.summary.count("### "), 4)
        self.assertNotIn("—", self.summary)
        self.assertIn("| total |", self.summary)
        self.assertTrue(self.summary.startswith("Size and test counts per repo"))
        self.assertIn("| scratch | 0 |", self.summary)

    def test_generated_at(self):
        self.assertRegex(self.data["generated_at"], r"^\d{4}-\d\d-\d\dT")

    def test_no_author_data(self):
        self.assertFalse(FORBIDDEN & set(keys(self.data)))

    def test_never_writes_in_target(self):
        self.assertEqual(self.before, self.after)


if __name__ == "__main__":
    unittest.main()
