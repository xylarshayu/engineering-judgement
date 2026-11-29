import os
import subprocess
import sys
import tempfile
import unittest

from tests.fixtures.build import build

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "engineering-judgement", "scripts", "manifest.py")
sys.path.insert(0, os.path.dirname(SCRIPT))

import manifest  # noqa: E402


def git(path, *args):
    return subprocess.run(["git", "-C", path, *args], check=True, capture_output=True, text=True).stdout.strip()


class ManifestTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = cls.tmp.name
        cls.products = build(cls.root)
        cls.rows = manifest.scan(cls.root)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_scan_lists_every_repo(self):
        expected = {(p, r) for p, repos in self.products.items() for r in repos} | {("tallyhub", "scratch")}
        self.assertEqual({(r["product"], r["repo"]) for r in self.rows}, expected)
        self.assertEqual(len(self.rows), len(expected))
        self.assertEqual([(r["product"], r["repo"]) for r in self.rows],
                         sorted((r["product"], r["repo"]) for r in self.rows))
        for row in self.rows:
            if row["repo"] == "scratch":
                continue
            path = os.path.join(self.root, row["product"], row["repo"])
            self.assertEqual(row["commit"], git(path, "rev-parse", "--short", "HEAD"))
            self.assertEqual(row["branch"], "main")
            self.assertEqual(row["date"], git(path, "log", "-1", "--format=%cI"))
            self.assertEqual(row["note"], "")

    def test_non_git_dir(self):
        row = next(r for r in self.rows if r["repo"] == "scratch")
        self.assertEqual((row["branch"], row["commit"], row["date"]), ("-", "-", "-"))
        self.assertEqual(row["note"], "not a git repo")

    def test_hidden_dirs_skipped(self):
        os.makedirs(os.path.join(self.root, ".hidden", "x"))
        os.makedirs(os.path.join(self.root, "tallyhub", ".cache"))
        try:
            self.assertEqual(manifest.scan(self.root), self.rows)
        finally:
            os.rmdir(os.path.join(self.root, ".hidden", "x"))
            os.rmdir(os.path.join(self.root, ".hidden"))
            os.rmdir(os.path.join(self.root, "tallyhub", ".cache"))

    def test_tsv_has_header(self):
        with tempfile.TemporaryDirectory() as run:
            out = os.path.join(run, "MANIFEST.tsv")
            subprocess.run([sys.executable, SCRIPT, self.root, "--out", out], check=True)
            with open(out) as f:
                lines = f.read().splitlines()
        self.assertEqual(lines[0], "product\trepo\tbranch\tcommit\tdate")
        self.assertEqual(len(lines) - 1, len(self.rows))
        for line, row in zip(lines[1:], self.rows):
            self.assertEqual(line, "\t".join(row[k] for k in ("product", "repo", "branch", "commit", "date")))


if __name__ == "__main__":
    unittest.main()
