import os
import subprocess

FILES = {
    "ledgerly/api": {
        "package.json": '{"name": "ledgerly-api", "dependencies": {"zod": "^3.0.0"}}\n',
        "src/ledger.ts": (
            "import { z } from 'zod';\n\n"
            "const Entry = z.object({ amount: z.number() });\n\n"
            "export function total(entries: unknown[]): number {\n"
            "  return entries.map((e) => Entry.parse(e).amount).reduce((a, b) => a + b, 0);\n"
            "}\n"
        ),
        "src/ledger.test.ts": (
            "import { total } from './ledger';\n\n"
            "it('sums amounts', () => {\n  expect(total([{ amount: 1 }, { amount: 2 }])).toBe(3);\n});\n\n"
            "test('empty is zero', () => {\n  expect(total([])).toBe(0);\n});\n"
        ),
        ".github/workflows/ci.yml": (
            "name: ci\non: [push]\njobs:\n  test:\n    runs-on: ubuntu-latest\n"
            "    steps:\n      - uses: actions/checkout@v4\n      - run: npm test\n"
        ),
        "Dockerfile": "FROM node:20\nWORKDIR /app\nCOPY . .\nCMD [\"node\", \"dist/index.js\"]\n",
    },
    "ledgerly/web": {
        "package.json": '{"name": "ledgerly-web"}\n',
        "src/format.ts": "export function money(n: number): string {\n  return `$${n.toFixed(2)}`;\n}\n",
        "src/format.test.ts": (
            "import { money } from './format';\n\n"
            "it('formats money', () => {\n  expect(money(1)).toBe('$1.00');\n});\n"
        ),
    },
    "ledgerly/empty": {"README.md": "# empty\n"},
    "tallyhub/app": {
        "package.json": '{"name": "tallyhub-app"}\n',
        "src/tally.ts": (
            "export function tally(items: unknown): number {\n"
            "  console.log('tallying');\n"
            "  const list = items as any;\n"
            "  const first = (list as any)[0] as any;\n"
            "  return first ? list.length : 0;\n"
            "}\n"
        ),
        "src/tally.test.ts": (
            "import { tally } from './tally';\n\n"
            "it('counts', () => {\n  expect(tally([1, 2])).toBe(2);\n});\n"
        ),
    },
    "parcelpoint/service": {
        "parcel.py": "def weight_class(kg):\n    return 'heavy' if kg > 20 else 'light'\n",
        "tests/test_parcel.py": (
            "from parcel import weight_class\n\n\n"
            "def test_heavy():\n    assert weight_class(25) == 'heavy'\n\n\n"
            "def test_light():\n    assert weight_class(1) == 'light'\n"
        ),
    },
    "notes-cli/notes-cli": {
        "package.json": '{"name": "notes-cli"}\n',
        "src/notes.ts": "export function add(notes: string[], n: string): string[] {\n  return [...notes, n];\n}\n",
        "src/notes.test.ts": (
            "import { add } from './notes';\n\n"
            "it('adds', () => {\n  expect(add([], 'a')).toEqual(['a']);\n});\n"
        ),
    },
}

ENV = {
    "GIT_AUTHOR_NAME": "Fixture",
    "GIT_AUTHOR_EMAIL": "fixture@example.com",
    "GIT_COMMITTER_NAME": "Fixture",
    "GIT_COMMITTER_EMAIL": "fixture@example.com",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_SYSTEM": os.devnull,
}


def _git(repo, *args):
    subprocess.run(
        ["git", "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false", "-C", repo, *args],
        check=True, capture_output=True, env={**os.environ, **ENV},
    )


def _write(repo, files):
    for rel, text in files.items():
        path = os.path.join(repo, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(text)


def build(root):
    products = {}
    for key, files in FILES.items():
        product, repo = key.split("/")
        path = os.path.join(root, product, repo)
        os.makedirs(path)
        _write(path, files)
        _git(path, "init")
        _git(path, "add", "-A")
        _git(path, "commit", "-m", "initial")
        products.setdefault(product, []).append(repo)
    _write(os.path.join(root, "tallyhub", "scratch"), {"notes.txt": "scratch\n"})
    return products
