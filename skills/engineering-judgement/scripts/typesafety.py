#!/usr/bin/env python3
"""Count TypeScript type-safety escapes per repo from a MANIFEST.tsv. Read-only on the target."""
import argparse
import json
import os
import re
from datetime import datetime, timezone

from metrics import classify, code_lines, read_manifest, walk

TS_EXT = {".ts", ".tsx"}
JS_EXT = {".js", ".jsx", ".mjs", ".cjs"}

PATTERNS = {
    "as_any": re.compile(r"\bas any\b"),
    "any_annotation": re.compile(r":\s*any\b|<any>|\bany\[\]|,\s*any>"),
    "as_unknown_as": re.compile(r"\bas unknown as\b"),
    "as_never": re.compile(r"\bas never\b"),
    "non_null": re.compile(r"[\w)\]]!(?=[.)\[,;])"),
}
TS_IGNORE = re.compile(r"@ts-(ignore|nocheck|expect-error)")
VALIDATION_LIBS = ["zod", "yup", "joi", "class-validator", "io-ts", "valibot", "ajv", "superstruct",
                   "@sinclair/typebox", "runtypes", "typia"]
IMPORT_RE = re.compile(r"""(?:\bfrom\s+|\brequire\(\s*)['"]([^'"]+)['"]""")


def package_name(spec):
    parts = spec.split("/")
    return "/".join(parts[:2] if spec.startswith("@") else parts[:1])


def analyze_ts(path):
    counts = dict.fromkeys([*PATTERNS, "ts_ignore"], 0)
    ts_lines = js_lines = 0
    libs = set()
    for p in walk(path):
        ext = os.path.splitext(p)[1].lower()
        rel = os.path.relpath(p, path).replace(os.sep, "/")
        if ext not in TS_EXT | JS_EXT or classify(rel, ext) != "app":
            continue
        with open(p, errors="ignore") as f:
            text = f.read()
        code = code_lines(text.splitlines(), ext)
        body = "\n".join(code)
        libs.update(n for n in map(package_name, IMPORT_RE.findall(body)) if n in VALIDATION_LIBS)
        if ext in JS_EXT:
            js_lines += len(code)
            continue
        ts_lines += len(code)
        for k, rx in PATTERNS.items():
            counts[k] += len(rx.findall(body))
        counts["ts_ignore"] += len(TS_IGNORE.findall(text))  # directives live in comments
    if not ts_lines:
        return {"applicable": False, "reason": "no TypeScript files"}
    return {"applicable": True, "ts_share": round(ts_lines / (ts_lines + js_lines), 3), "ts_lines": ts_lines,
            "per_1000": {k: round(n * 1000 / ts_lines, 2) for k, n in counts.items()}, "counts": counts,
            "validation_libraries": sorted(libs)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--root", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    repos = {}
    for product, repo in read_manifest(args.manifest):
        repos.setdefault(product, {})[repo] = analyze_ts(os.path.join(args.root, product, repo))
    data = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "repos": repos}
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()
