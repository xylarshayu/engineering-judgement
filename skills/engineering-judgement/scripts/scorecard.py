#!/usr/bin/env python3
"""Combine verifier and blind-judge scores into the health scorecard by a fixed rule."""
import argparse
import json
import math
import os
import shutil
import statistics
import sys
from datetime import datetime, timezone

PASSES = ("engineering", "design")
RULES = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "references", "aggregation.md")
TITLES = {"engineering": "Engineering system", "design": "Design"}
FORMATS = {"engineering": "g", "design": ".1f"}  # a median of whole numbers is whole; design rounds to 0.5
LABELS = {
    "engineering": {
        "codebase_maturity": "Codebase maturity", "organization_coherence": "Organization coherence",
        "code_cleanliness": "Code cleanliness", "architecture_fit": "Architecture fit",
        "runtime_robustness": "Runtime robustness", "modernity": "Modernity", "security_posture": "Security posture",
        "operability_observability": "Operability and observability", "docs_onboarding": "Docs and onboarding",
        "verification_breadth": "Verification breadth", "verification_honesty": "Verification honesty",
        "ci_gating": "CI gating", "test_maintainability": "Test maintainability",
    },
    "design": {
        "solution_design": "Solution design", "api_contract_discipline": "API and contract discipline",
        "type_safety": "Type safety", "structure_and_boundaries": "Structure and boundaries",
        "implementation_quality": "Implementation quality",
        "engineering_proportionality": "Engineering proportionality", "tech_debt": "Tech debt (10 = little)",
        "problem_solving_novelty": "Problem-solving novelty (5 = standard patterns done well)",
    },
}


def mean(xs):
    return sum(xs) / len(xs)


def half_up(x):
    return math.floor(x * 2 + 0.5) / 2


def sources_of(block):
    return [block["verifier"], *block["judges"]]


def check_complete(name, sources):
    products = set().union(*sources)
    dims = {d for s in sources for p in s.values() for d in p}
    for s in sources:
        for p in sorted(products):
            for d in sorted(dims):
                if d not in s.get(p, {}):
                    raise ValueError(f"missing score: pass {name}, product {p}, dimension {d}")
    return sorted(products), sorted(dims)


def aggregate(matrices):
    cells, disagreements = {}, []
    for name in PASSES:
        sources = sources_of(matrices[name])
        products, dims = check_complete(name, sources)
        combine = statistics.median if name == "engineering" else lambda v: half_up(mean(v))
        cells[name] = {}
        for p in products:
            cells[name][p] = {}
            for d in dims:
                values = [s[p][d] for s in sources]
                cells[name][p][d] = combine(values)
                if max(values) - min(values) >= 2:
                    disagreements.append({"pass": name, "product": p, "dim": d,
                                          "spread": max(values) - min(values)})
    means = {}
    for p in cells["engineering"]:
        eng = mean(list(cells["engineering"][p].values()))
        des = mean(list(cells["design"][p].values()))
        means[p] = {"engineering": eng, "design": des, "combined": 0.5 * eng + 0.5 * des}
    return {**cells, "means": means, "disagreements": disagreements}


def dimension_table(name, cells):
    products = sorted(cells)
    labels = LABELS[name]
    unknown = sorted(set(cells[products[0]]) - set(labels))
    if unknown:
        raise ValueError(f"unknown {name} dimension: {', '.join(unknown)}")
    lines = [f"| {TITLES[name]} | " + " | ".join(products) + " |", "|---|" + "---|" * len(products)]
    lines += [f"| {label} | " + " | ".join(format(cells[p][d], FORMATS[name]) for p in products) + " |"
              for d, label in labels.items() if d in cells[products[0]]]
    return lines


def to_markdown(result):
    solo = len(result["means"]) <= 2
    order = sorted(result["means"].items(), key=lambda kv: kv[0] if solo else (-kv[1]["combined"], kv[0]))
    lines = ["Health scorecard, scores out of 10.", "",
             "| Product | Engineering | Design | Combined |", "|---|---|---|---|"]
    lines += [f"| {p} | {m['engineering']:.1f} | {m['design']:.1f} | {m['combined']:.1f} |"
              for p, m in order]
    for name in PASSES:
        lines += ["", *dimension_table(name, result[name])]
    return "\n".join(lines) + "\n"


def init_rules(run):
    scoring = os.path.join(run, "scoring")
    if os.path.isdir(scoring) and any(f.endswith(".json") for f in os.listdir(scoring)):
        raise ValueError("scores already exist in this run; the rule must be fixed before any score")
    for sub in ("reports", "judging"):
        if any(files for _, _, files in os.walk(os.path.join(run, sub))):
            raise ValueError(f"{sub}/ already holds files; the rule must be fixed before any report or score")
    target = os.path.join(run, "aggregation.md")
    if os.path.exists(target):
        raise ValueError("aggregation.md already exists; the rule is fixed once per run")
    os.makedirs(run, exist_ok=True)
    shutil.copyfile(RULES, target)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(target, "a", encoding="utf-8") as f:
        f.write(f"\nfixed-before-scores: {stamp}\n")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        if argv[:1] == ["init-rules"]:
            ap = argparse.ArgumentParser(prog="scorecard.py init-rules")
            ap.add_argument("run")
            init_rules(ap.parse_args(argv[1:]).run)
            return 0
        ap = argparse.ArgumentParser(description=__doc__)
        ap.add_argument("matrices")
        ap.add_argument("--out", required=True)
        ap.add_argument("--md", required=True)
        args = ap.parse_args(argv)
        with open(args.matrices, encoding="utf-8") as f:
            result = aggregate(json.load(f))
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump({"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                       **result, "means": {p: {k: round(v, 2) for k, v in m.items()}
                                           for p, m in result["means"].items()}}, f, indent=2)
        with open(args.md, "w", encoding="utf-8") as f:
            f.write(to_markdown(result))
        return 0
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
