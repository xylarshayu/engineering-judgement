import json
import os
import subprocess
import sys
import tempfile
import unittest

from tests.fixtures.build import build

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "engineering-judgement", "scripts", "typesafety.py")
sys.path.insert(0, os.path.dirname(SCRIPT))

import typesafety  # noqa: E402


class TypesafetyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = cls.tmp.name
        build(cls.root)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_counts_as_any(self):
        r = typesafety.analyze_ts(os.path.join(self.root, "tallyhub", "app"))
        self.assertTrue(r["applicable"])
        self.assertEqual(r["counts"]["as_any"], 3)
        self.assertEqual(r["per_1000"]["as_any"], round(3000 / r["ts_lines"], 2))
        self.assertEqual(set(r["counts"]), set(r["per_1000"]))

    def test_python_not_applicable(self):
        r = typesafety.analyze_ts(os.path.join(self.root, "parcelpoint", "service"))
        self.assertEqual(r, {"applicable": False, "reason": "no TypeScript files"})

    def test_empty_and_non_git_not_applicable(self):
        for rel in (("ledgerly", "empty"), ("tallyhub", "scratch")):
            self.assertFalse(typesafety.analyze_ts(os.path.join(self.root, *rel))["applicable"])

    def test_validation_lib_detected(self):
        r = typesafety.analyze_ts(os.path.join(self.root, "ledgerly", "api"))
        self.assertIn("zod", r["validation_libraries"])

    def test_tests_and_comments_not_counted(self):
        with tempfile.TemporaryDirectory() as d:
            for rel, text in {
                "src/a.ts": "// const x = y as any;\nconst z = w as any;\nconst n = a!.b;\nconst m: Record<string, any> = {};\n// @ts-ignore\n",
                "src/a.test.ts": "const t = u as any;\nconst v = (u as any) as never;\n",
                "tests/b.ts": "const t = u as any;\n",
                "src/types.d.ts": "declare const q: any;\n",
                "src/c.js": "const ok = 1;\nconst two = 2;\n",
            }.items():
                os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
                with open(os.path.join(d, rel), "w") as f:
                    f.write(text)
            r = typesafety.analyze_ts(d)
        self.assertEqual(r["counts"]["as_any"], 1)
        self.assertEqual(r["counts"]["as_never"], 0)
        self.assertEqual(r["counts"]["any_annotation"], 1)
        self.assertEqual(r["counts"]["non_null"], 1)
        self.assertEqual(r["counts"]["ts_ignore"], 1)
        self.assertEqual(r["ts_lines"], 3)
        self.assertEqual(r["ts_share"], 0.6)

    def test_validation_lib_subpath_imports(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "src"))
            with open(os.path.join(d, "src", "a.ts"), "w") as f:
                f.write("import { z } from 'zod/v4';\nimport { Value } from '@sinclair/typebox/value';\n"
                        "import x from 'ajv/dist/2020';\nimport y from '@scope/other/zod';\n")
            r = typesafety.analyze_ts(d)
        self.assertEqual(r["validation_libraries"], ["@sinclair/typebox", "ajv", "zod"])

    def test_cli_writes_json(self):
        manifest = os.path.join(self.root, "MANIFEST.tsv")
        with open(manifest, "w") as f:
            f.write("product\trepo\n" + "ledgerly\tapi\nparcelpoint\tservice\n")
        out = os.path.join(self.root, "run", "metrics", "typesafety.json")
        subprocess.run([sys.executable, SCRIPT, "--manifest", manifest, "--root", self.root, "--out", out],
                       check=True, capture_output=True)
        with open(out) as f:
            data = json.load(f)
        self.assertIn("zod", data["repos"]["ledgerly"]["api"]["validation_libraries"])
        self.assertFalse(data["repos"]["parcelpoint"]["service"]["applicable"])


if __name__ == "__main__":
    unittest.main()
