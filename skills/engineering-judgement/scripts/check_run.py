#!/usr/bin/env python3
"""Validate a finished run folder against the skill's trust properties."""
import argparse
import glob
import json
import os
import re
import sys
from datetime import datetime, timezone

from anonymize import leaks
from metrics import read_manifest

PAGES = ("methodology", "facts", "health")
TAGS = ("[read]", "[ran]", "[script]", "[inferred]", "[n/a: ")
PATH_MARKERS = ("/home/", "/Users/", "/root/", "/tmp/", "/var/folders/", "/mnt/", "C:\\Users", "C:\\\\Users")
FRESH_MARKERS = (re.compile(r'<[a-z][^>]*\sdata-pf-changed='), re.compile(r'<script[^>]*\sid=["\']?pf-changes\b'))
DIRECTION = re.compile(r'^<span title="[^"]*">[↑↓◦]</span>')
STAMP = re.compile(r"^fixed-before-scores: (\S+)$", re.M)
CODE = re.compile(r"<(script|style)\b(?![^>]*type=[\"']?application/json)[^>]*>.*?</\1\s*>", re.S | re.I)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_time(s):
    dt = datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def read_terms(path):
    """(line number, term) pairs; failures name the number so output never shows a private term."""
    return [(n, t) for n, t in enumerate((line.strip() for line in read(path).splitlines()), 1)
            if t and not t.startswith("#")]


def page_text(path):
    text = read(path)
    return CODE.sub("", text) if path.endswith(".html") else text


def page_file(run, page, name):
    return os.path.join(run, "pages", page, name)


def check_manifest(run):
    path = os.path.join(run, "MANIFEST.tsv")
    if not os.path.isfile(path):
        return ["check 1: MANIFEST.tsv is missing"]
    if not read_manifest(path):
        return ["check 1: MANIFEST.tsv has no product rows"]
    return []


def check_order(run):
    path = os.path.join(run, "aggregation.md")
    if not os.path.isfile(path):
        return ["check 2: aggregation.md is missing"]
    found = STAMP.findall(read(path))
    if not found:
        return ["check 2: aggregation.md has no fixed-before-scores stamp"]
    for raw in reversed(found):
        try:
            stamp = parse_time(raw)
            break
        except ValueError:
            continue
    else:
        return [f"check 2: unparseable stamp {found[-1]!r}"]
    files = sorted(glob.glob(os.path.join(run, "scoring", "*.json")))
    if not files:
        return ["check 2: no scoring/*.json to compare against"]
    out = []
    for f in files:
        name = os.path.basename(f)
        try:
            stamped = json.loads(read(f)).get("generated_at")
            generated = parse_time(stamped)
        except (ValueError, AttributeError, TypeError):
            out.append(f"check 2: scoring/{name} has no valid generated_at")
            continue
        if not stamp < generated:
            out.append(f"check 2: aggregation stamp {raw} is not earlier than scoring/{name} generated_at")
    return out


def check_pages_exist(run):
    return [f"check 3: pages/{p}/{n} is missing" for p in PAGES for n in ("plan.md", "index.html")
            if not os.path.isfile(page_file(run, p, n))]


def check_facts_tags(run):
    path = page_file(run, "facts", "plan.md")
    if not os.path.isfile(path):
        return []
    cells = [line.split("|")[1].strip() for line in read(path).splitlines() if line.startswith("|")]
    rows = [c for c in cells if DIRECTION.match(c)]
    if not rows:
        return ["check 4: facts plan has no direction-marked rows"]
    return [f"check 4: facts row has no evidence tag: {c}" for c in rows if not any(t in c for t in TAGS)]


def existing(run, names):
    return [p for p in (page_file(run, pg, n) for pg in PAGES for n in names) if os.path.isfile(p)]


def check_not_checked(run):
    return [f"check 5: 'not checked' in {os.path.relpath(p, run)}" for p in existing(run, ("plan.md", "index.html"))
            if "not checked" in read(p).lower()]


def check_leaks(run, terms):
    out = []
    for p in existing(run, ("index.html",)):
        text = page_text(p)
        out += [f"check 6: local path {m!r} in {os.path.relpath(p, run)}" for m in PATH_MARKERS if m in text]
    for p in existing(run, ("plan.md", "index.html")):
        low = page_text(p).lower()
        out += [f"check 6: term #{n} in {os.path.relpath(p, run)}" for n, t in terms if t.lower() in low]
    return out


def check_fresh(run):
    return [f"check 7: {os.path.relpath(p, run)} was not rendered fresh ({m.pattern})"
            for p in existing(run, ("index.html",)) for m in FRESH_MARKERS if m.search(read(p))]


def check_reviews(run):
    out = []
    for page in PAGES:
        files = sorted(glob.glob(os.path.join(run, "checks", f"{page}--check-*.md")))
        if not files:
            out.append(f"check 8: no checks/{page}--check-*.md")
        out += [f"check 8: {os.path.relpath(f, run)} has no '## Dispositions' section"
                for f in files if not re.search(r"^## Dispositions\s*$", read(f), re.M)]
    return out


def check_scorecard(run):
    card, plan = os.path.join(run, "scoring", "scorecard.md"), page_file(run, "health", "plan.md")
    if not (os.path.isfile(card) and os.path.isfile(plan)):
        return ["check 9: scoring/scorecard.md or the health plan.md is missing"]
    plan_lines = {line.strip() for line in read(plan).splitlines()}
    table = [line.strip() for line in read(card).splitlines() if line.startswith("|")]
    if not table:
        return ["check 9: scorecard.md has no table"]
    return [f"check 9: scorecard line not in health plan: {line}" for line in table if line not in plan_lines]


def check_bundle(run, terms):
    manifest = os.path.join(run, "MANIFEST.tsv")
    products = {p: [p] for p, _ in read_manifest(manifest)} if os.path.isfile(manifest) else {}
    if 0 < len(products) <= 2:
        return []  # solo mode has no blind judging
    bundle = os.path.join(run, "judging", "bundle")
    files = [os.path.join(dp, fn) for dp, _, fns in os.walk(bundle) for fn in fns]
    if not files:
        return ["check 10: judging/bundle/ is missing or empty"]
    out = []
    if glob.glob(os.path.join(run, "judging", "**", "alias-map.json"), recursive=True):
        out.append("check 10: alias-map.json is under judging/")
    for f in files:
        rel = os.path.relpath(f, bundle)
        try:
            text = read(f)
        except UnicodeDecodeError:
            text = ""
        both = rel + "\n" + text
        out += [f"check 10: term #{n} in bundle {rel}" for n, t in terms if t.lower() in both.lower()]
        out += [f"check 10: product {t!r} in bundle {rel}" for t in leaks(both, products)]
    return out


def check_clean_targets(run):
    out = []
    for f in sorted(glob.glob(os.path.join(run, "runs", "*.json"))):
        try:
            status = json.loads(read(f)).get("git_status_after") or ""
        except (ValueError, AttributeError):
            out.append(f"check 11: runs/{os.path.basename(f)} is not a JSON object")
            continue
        if str(status).strip():
            out.append(f"check 11: runs/{os.path.basename(f)} git_status_after is not clean")
    return out


def check(run_dir, terms_file=None):
    terms = read_terms(terms_file) if terms_file else []
    return (check_manifest(run_dir) + check_order(run_dir) + check_pages_exist(run_dir)
            + check_facts_tags(run_dir) + check_not_checked(run_dir) + check_leaks(run_dir, terms)
            + check_fresh(run_dir) + check_reviews(run_dir) + check_scorecard(run_dir)
            + check_bundle(run_dir, terms) + check_clean_targets(run_dir))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("run")
    ap.add_argument("--terms")
    args = ap.parse_args()
    failures = check(args.run, args.terms)
    for f in failures:
        print(f)
    print("run check passed" if not failures else f"{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
