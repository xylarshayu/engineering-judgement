import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "engineering-judgement", "scripts", "anonymize.py")
sys.path.insert(0, os.path.dirname(SCRIPT))

import anonymize  # noqa: E402

HEADER = "product\trepo\tbranch\tcommit\tdate\n"


class Workspace(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = self.tmp.name

    def path(self, *parts):
        return os.path.join(self.dir, *parts)

    def write(self, rel, content, mode="w"):
        p = self.path(rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, mode) as f:
            f.write(content)
        return p

    def run_cli(self, manifest_rows, *extra, mapfile="private/map.json", seed="s"):
        self.write("MANIFEST.tsv", HEADER + "".join(f"{p}\t{r}\tmain\tabc\t2026\n" for p, r in manifest_rows))
        return subprocess.run(
            [sys.executable, SCRIPT, "--manifest", self.path("MANIFEST.tsv"), "--in", self.path("reports"),
             "--out", self.path("bundle"), "--map", self.path(mapfile), "--seed", seed, *extra],
            capture_output=True, text=True)

    def alias(self, product):
        with open(self.path("private/map.json")) as f:
            return json.load(f)["aliases"][product]


class AnonymizeTest(Workspace):
    def test_overlapping_names(self):
        aliases = anonymize.alias_map(["core", "core-api"], "s")
        terms = {"core": ["core"], "core-api": ["core-api"]}
        out = anonymize.anonymize("core and core-api and Core, but score and core2 stay", terms, aliases)
        self.assertEqual(out, f"{aliases['core']} and {aliases['core-api']} and {aliases['core']}, "
                              "but score and core2 stay")

    def test_separator_and_case_variants(self):
        aliases = {"core-api": "Project-A", "acme": "Project-B"}
        terms = {"core-api": ["core-api"], "acme": ["acme", "acme-web"]}
        repos = {"acme": ["acme-web"]}
        for v in ("core_api", "coreApi", "core api", "CoreAPI", "core.api", "Core-Api"):
            self.assertEqual(anonymize.anonymize(f"x {v} y", terms, aliases, repos), "x Project-A y", v)
            self.assertEqual(anonymize.leaks(f"x {v} y", terms), ["coreapi"], v)
        for v in ("AcmeWeb", "acme web", "acme_web"):
            self.assertEqual(anonymize.anonymize(v, terms, aliases, repos), "Project-B repo 1", v)
            self.assertEqual(anonymize.leaks(v, terms), ["acmeweb"], v)

    def test_alias_text_not_flagged(self):
        self.assertEqual(anonymize.leaks("Project-A repo 1", {"": ["a", "repo"]}), [])

    def test_repo_names_numbered(self):
        out = anonymize.anonymize("web, api and acme", {"acme": ["acme", "api", "web"]}, {"acme": "Project-A"},
                                  {"acme": ["api", "web"]})
        self.assertEqual(out, "Project-A repo 2, Project-A repo 1 and Project-A")

    def test_leaks_use_boundaries(self):
        self.assertEqual(anonymize.leaks("score Core", {"": ["core"]}), ["core"])
        self.assertEqual(anonymize.leaks("score", {"": ["core"]}), [])

    def test_order_not_folder_order(self):
        names = ["a", "b", "c", "d"]
        orders = [[m[n] for n in names] for m in (anonymize.alias_map(names, s) for s in ("s1", "s2", "s3"))]
        letters = ["Project-A", "Project-B", "Project-C", "Project-D"]
        self.assertTrue(any(o != letters for o in orders))
        self.assertEqual(sorted(orders[0]), letters)

    def test_sorted_order_reshuffled(self):
        names = ["alpha", "bravo", "charlie"]
        identity = sorted(names, key=lambda p: anonymize.hashlib.sha256(("seed4" + p).encode()).hexdigest())
        self.assertEqual(identity, names)
        m = anonymize.alias_map(names, "seed4")
        self.assertNotEqual([m[n] for n in names], ["Project-A", "Project-B", "Project-C"])
        self.assertEqual(sorted(m.values()), ["Project-A", "Project-B", "Project-C"])
        self.assertEqual(anonymize.alias_map(names, "seed4"), m)

    def test_underscore_joins_product_names(self):
        terms, aliases, repos = {"acme": ["acme", "ledger", "zeta"]}, {"acme": "Project-A"}, {"acme": ["ledger"]}
        out = anonymize.anonymize("acme_client, ACME_API_KEY, zeta_mode and ledger", terms, aliases, repos)
        self.assertEqual(out, "Project-A_client, Project-A_API_KEY, Project-A_mode and Project-A repo 1")
        self.assertEqual(anonymize.leaks("acme_client and zeta_mode", terms, repos), ["acme", "zeta"])

    def test_underscore_is_part_of_a_repo_word(self):
        terms, aliases, repos = {"acme": ["acme", "ledger"]}, {"acme": "Project-A"}, {"acme": ["ledger"]}
        out = anonymize.anonymize("ledger_rules and ledger", terms, aliases, repos)
        self.assertEqual(out, "ledger_rules and Project-A repo 1")
        self.assertEqual(anonymize.leaks("ledger_rules", terms, repos), [])

    def test_generic_repo_name_untouched(self):
        self.write("reports/r.md", "api_contract_discipline: the api and acme-web of Acme\n")
        res = self.run_cli([("Acme", "api"), ("Acme", "acme-web"), ("Zed", "zed-core")])
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stderr.count("notice: repo name 'api'"), 1)
        alias = self.alias("Acme")
        with open(self.path("bundle", "r.md")) as f:
            self.assertEqual(f.read(), f"api_contract_discipline: the api and {alias} repo 1 of {alias}\n")

    def test_paths_masked(self):
        self.write("reports/Acme/r.md", "see /tmp/x/acme-web/src and Acme\n")
        res = self.run_cli([("Acme", "acme-web")], "--mask", "/tmp/x")
        self.assertEqual(res.returncode, 0, res.stderr)
        alias = self.alias("Acme")
        with open(self.path("bundle", alias, "r.md")) as f:
            self.assertEqual(f.read(), f"see <ROOT>/{alias} repo 1/src and {alias}\n")

    def test_leak_exits_nonzero(self):
        self.write("reports/r.md", "uses Zebra internally\n")
        extra = self.write("extra.txt", "# comment\n\nZebra\n")
        res = self.run_cli([("Acme", "acme-web")], "--extra-terms", extra)
        self.assertEqual(res.returncode, 1)
        self.assertIn("r.md: zebra", res.stderr)
        self.assertTrue(os.path.exists(self.path("bundle", "r.md")))

    def test_extra_term_with_product_is_replaced(self):
        self.write("reports/r.md", "Zebra tool\n")
        extra = self.write("extra.txt", "Acme\tZebra\n")
        res = self.run_cli([("Acme", "acme-web")], "--extra-terms", extra)
        self.assertEqual(res.returncode, 0, res.stderr)
        with open(self.path("bundle", "r.md")) as f:
            self.assertEqual(f.read(), f"{self.alias('Acme')} tool\n")

    def test_shared_repo_name_untouched(self):
        self.write("reports/r.md", "web and acme-api and zed\n")
        res = self.run_cli([("Acme", "web"), ("Acme", "acme-api"), ("Zed", "web")])
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stderr.count("notice: repo name 'web'"), 1)
        with open(self.path("bundle", "r.md")) as f:
            self.assertEqual(f.read(), f"web and {self.alias('Acme')} repo 1 and {self.alias('Zed')}\n")

    def test_output_collision_refused(self):
        self.write("reports/Acme.md", "a\n")
        self.write("reports/acme.md", "b\n")
        res = self.run_cli([("Acme", "acme-web")])
        self.assertEqual(res.returncode, 2)
        self.assertIn("Acme.md", res.stderr)
        self.assertIn("acme.md", res.stderr)
        self.assertFalse(os.path.exists(self.path("bundle")))

    def test_mask_symlink_and_trailing_slash(self):
        real = self.path("real")
        os.makedirs(real)
        os.symlink(real, self.path("link"))
        self.write("reports/r.md", f"{real}/a and {self.path('link')}/b\n")
        res = self.run_cli([("Acme", "acme-web")], "--mask", self.path("link") + "/")
        self.assertEqual(res.returncode, 0, res.stderr)
        with open(self.path("bundle", "r.md")) as f:
            self.assertEqual(f.read(), "<ROOT>/a and <ROOT>/b\n")

    def test_map_outside_bundle(self):
        self.write("reports/r.md", "x\n")
        res = self.run_cli([("Acme", "acme-web")], mapfile="bundle/map.json")
        self.assertEqual(res.returncode, 2)
        self.assertFalse(os.path.exists(self.path("bundle")))

    def test_names_anonymized_and_binary_skipped(self):
        self.write("reports/Acme/acme-web.md", "ok\n")
        self.write("reports/blob.bin", b"\xff\xfe\x00\x80", mode="wb")
        res = self.run_cli([("Acme", "acme-web")])
        self.assertEqual(res.returncode, 0, res.stderr)
        alias = self.alias("Acme")
        self.assertTrue(os.path.exists(self.path("bundle", alias, f"{alias} repo 1.md")))
        self.assertFalse(os.path.exists(self.path("bundle", "blob.bin")))
        self.assertIn("skipped binary: blob.bin", res.stderr)


if __name__ == "__main__":
    unittest.main()
