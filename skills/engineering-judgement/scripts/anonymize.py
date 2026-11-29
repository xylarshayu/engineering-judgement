#!/usr/bin/env python3
"""Turn named reports into a letter-anonymized bundle so judges score blind."""
import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone

from metrics import read_manifest

BARE = ""  # terms key for leak-check-only terms


def alias_map(products, seed):
    ordered = sorted(products, key=lambda p: hashlib.sha256((seed + p).encode()).hexdigest())
    return {p: f"Project-{chr(ord('A') + i)}" for i, p in enumerate(ordered)}


def pattern(words):
    words = sorted({w for w in words if w}, key=len, reverse=True)
    if not words:
        return None
    return re.compile(r"(?<![A-Za-z0-9])(?:" + "|".join(map(re.escape, words)) + r")(?![A-Za-z0-9])", re.I)


def anonymize(text, terms, aliases, repos=None):
    """Product and extra terms become the alias; repos[product] (sorted) become '<alias> repo <n>'."""
    replacement = {}
    for product, ts in terms.items():
        if product == BARE:
            continue
        product_repos = (repos or {}).get(product, [])
        for n, repo in enumerate(product_repos, 1):
            replacement[repo.lower()] = f"{aliases[product]} repo {n}"
        for t in ts:
            if t == product or t not in product_repos:
                replacement[t.lower()] = aliases[product]
    regex = pattern(replacement)
    return regex.sub(lambda m: replacement[m.group(0).lower()], text) if regex else text


def leaks(text, terms):
    regex = pattern(t for ts in terms.values() for t in ts)
    return sorted({m.group(0).lower() for m in regex.finditer(text)}) if regex else []


def read_extra(path, aliases):
    extra = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            product, tab, term = line.partition("\t")
            if not tab:
                extra.setdefault(BARE, []).append(line.strip())
            elif product in aliases:
                extra.setdefault(product, []).append(term.strip())
            else:
                sys.exit(f"extra-terms: unknown product {product!r}")
    return extra


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--map", required=True)
    ap.add_argument("--seed", required=True)
    ap.add_argument("--extra-terms")
    ap.add_argument("--mask", action="append", default=[])
    args = ap.parse_args()

    out_root = os.path.realpath(args.out)
    map_path = os.path.realpath(args.map)
    if os.path.commonpath([map_path, out_root]) == out_root:
        print("refusing: --map is inside --out", file=sys.stderr)
        return 2

    rows = read_manifest(args.manifest)
    products = sorted({p for p, _ in rows})
    aliases = alias_map(products, args.seed)
    repos = {p: sorted({r for q, r in rows if q == p}) for p in products}
    terms = {p: [p] + repos[p] for p in products}
    for key, ts in (read_extra(args.extra_terms, aliases) if args.extra_terms else {}).items():
        terms.setdefault(key, []).extend(ts)

    def scrub(s):
        for m in args.mask:
            s = s.replace(m.rstrip("/"), "<ROOT>")
        return anonymize(s, terms, aliases, repos)

    found, skipped = [], []
    for dp, dns, fns in os.walk(args.src):
        dns.sort()
        for fn in sorted(fns):
            path = os.path.join(dp, fn)
            rel = os.path.relpath(path, args.src)
            try:
                with open(path, encoding="utf-8") as f:
                    text = f.read()
            except UnicodeDecodeError:
                skipped.append(rel)
                continue
            out_rel = os.sep.join(scrub(part) for part in rel.split(os.sep))
            body = scrub(text)
            dest = os.path.join(args.out, out_rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as f:
                f.write(body)
            found += [f"{out_rel}: {t}" for t in leaks(out_rel + "\n" + body, terms)]

    os.makedirs(os.path.dirname(map_path), exist_ok=True)
    with open(map_path, "w", encoding="utf-8") as f:
        json.dump({"generated_at": datetime.now(timezone.utc).isoformat(), "seed": args.seed,
                   "aliases": aliases}, f, indent=2)
    for rel in skipped:
        print(f"skipped binary: {rel}", file=sys.stderr)
    for line in found:
        print(line, file=sys.stderr)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
