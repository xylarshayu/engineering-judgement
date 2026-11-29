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
GENERIC = {"api", "app", "web", "ui", "server", "client", "backend", "frontend", "service", "core", "common", "shared",
           "docs", "empty", "scratch", "infra", "lib", "cli", "admin", "mobile", "worker", "gateway", "site", "portal"}


def alias_map(products, seed):
    names, salt = sorted(products), seed
    while True:
        ordered = sorted(names, key=lambda p: hashlib.sha256((salt + p).encode()).hexdigest())
        if len(names) < 2 or ordered != names:  # letters must not follow the alphabetical order of names
            return {p: f"Project-{chr(ord('A') + i)}" for i, p in enumerate(ordered)}
        salt += "#"


TOKEN = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|[0-9]+")
ALIAS = re.compile(r"Project-[A-Z]+(?: repo \d+)?")


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def term_pattern(term):
    return r"[-_ .]?".join(map(re.escape, TOKEN.findall(term)))


def repo_words(terms, repos):
    """Repo names that are not also a product name or extra term."""
    repos = repos or {}
    named = {norm(t) for p, ts in terms.items() for t in ts if t == p or t not in repos.get(p, [])}
    return {norm(r) for rs in repos.values() for r in rs} - named


def pattern(words, repo=frozenset()):
    """`_` splits words around product names (acme_client) but not around repo names (api_contract_discipline)."""
    words = sorted({w for w in words if TOKEN.search(w)}, key=len, reverse=True)
    if not words:
        return None
    edge = {True: (r"(?<![A-Za-z0-9_])", r"(?![A-Za-z0-9_])"), False: (r"(?<![A-Za-z0-9])", r"(?![A-Za-z0-9])")}
    alts = ["{0}{2}{1}".format(*edge[norm(w) in repo], term_pattern(w)) for w in words]
    return re.compile("|".join(alts), re.I)


def anonymize(text, terms, aliases, repos=None):
    """Product and extra terms become the alias; listed repos[product] (sorted) become '<alias> repo <n>'."""
    replacement = {}
    for product, ts in terms.items():
        if product == BARE:
            continue
        product_repos = (repos or {}).get(product, [])
        for n, repo in enumerate(product_repos, 1):
            if repo in ts:
                replacement[norm(repo)] = f"{aliases[product]} repo {n}"
        for t in ts:
            if t == product or t not in product_repos:
                replacement[norm(t)] = aliases[product]
    regex = pattern((t for ts in terms.values() for t in ts if norm(t) in replacement), repo_words(terms, repos))
    return regex.sub(lambda m: replacement[norm(m.group(0))], text) if regex else text


def leaks(text, terms, repos=None):
    regex = pattern((t for ts in terms.values() for t in ts), repo_words(terms, repos))
    return sorted({norm(m.group(0)) for m in regex.finditer(ALIAS.sub("", text))}) if regex else []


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
    owners = {}
    for p in products:
        for r in repos[p]:
            owners.setdefault(norm(r), set()).add(p)
    names = {norm(p) for p in products}
    shared = {k for k, v in owners.items() if len(v) > 1 and k not in names}
    for k in sorted(shared):
        print(f"notice: repo name {k!r} is shared by {len(owners[k])} products; not replaced or leak-checked",
              file=sys.stderr)
    generic = (GENERIC & owners.keys()) - shared - names
    for k in sorted(generic):
        print(f"notice: repo name {k!r} is a generic word that cannot identify a product; not replaced or leak-checked", file=sys.stderr)
    terms = {p: [p] + [r for r in repos[p] if norm(r) not in shared | generic] for p in products}
    for key, ts in (read_extra(args.extra_terms, aliases) if args.extra_terms else {}).items():
        terms.setdefault(key, []).extend(ts)

    masks = {m.rstrip("/") for path in args.mask for m in (path, os.path.realpath(path))} - {""}
    masks = sorted(masks, key=len, reverse=True)

    def scrub(s):
        for m in masks:
            s = s.replace(m, "<ROOT>")
        return anonymize(s, terms, aliases, repos)

    planned, skipped, sources = [], [], {}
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
            if out_rel in sources:
                print(f"refusing: {sources[out_rel]} and {rel} both map to {out_rel}", file=sys.stderr)
                return 2
            sources[out_rel] = rel
            planned.append((out_rel, scrub(text)))

    found = []
    for out_rel, body in planned:
        dest = os.path.join(args.out, out_rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(body)
        found += [f"{out_rel}: {t}" for t in leaks(out_rel + "\n" + body, terms, repos)]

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
