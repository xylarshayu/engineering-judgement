#!/usr/bin/env python3
"""Score the facts page's rows by one fixed rule and recompute which table cells are bold."""
import argparse
import json
import re
import sys
from datetime import datetime, timezone

DIR_RE = re.compile(r'^\s*<span title="[^"]*">([↑↓◦])</span>\s*')


def beats(direction, a, b):
    return a > b if direction == "up" else a < b


def solo_points(r, value):
    meets, partial = r["threshold"]["meets"], r["threshold"]["partial"]
    if r["dir"] == "up":
        return 1 if value >= meets else 0.5 if value >= partial else 0
    return 1 if value <= meets else 0.5 if value <= partial else 0


def comparative_points(r, products):
    v = r["values"]
    return {p: sum(1 if beats(r["dir"], v[p], v[q]) else 0.5 if v[p] == v[q] else 0
                   for q in products if q != p) for p in products}


def drop_reason(r, products, comparative):
    if r.get("exclude"):
        return r["exclude"]
    missing = [p for p in products if r["values"].get(p) is None]
    if missing:
        return "n/a for " + ", ".join(missing)
    if comparative:
        if len({r["values"][p] for p in products}) == 1:
            return "all tie"
    elif "threshold" not in r:
        return "no threshold"
    return None


def mean(xs):
    return sum(xs) / len(xs)


def score(data):
    products = data["products"]
    comparative = len(products) >= 3
    used, dropped = [], []
    for r in data["rows"]:
        if r.get("dir") not in ("up", "down"):
            sys.exit(f"score: row '{r.get('label')}' has dir {r.get('dir')!r}; use \"up\" or \"down\"")
        reason = drop_reason(r, products, comparative)
        if reason:
            dropped.append({"label": r["label"], "reason": reason})
            continue
        points = comparative_points(r, products) if comparative else \
            {p: solo_points(r, r["values"][p]) for p in products}
        used.append({**r, "points": points})

    scale = 10 / (len(products) - 1) if comparative else 10
    by_chapter = {}
    for r in used:
        by_chapter.setdefault(r["chapter"], []).append(r)
    chapters = {c: {p: mean([r["points"][p] for r in rs]) * scale for p in products}
                for c, rs in by_chapter.items()}
    overall = {p: mean([ch[p] for ch in chapters.values()]) for p in products} if chapters else {}
    return {"mode": "comparative" if comparative else "solo", "chapters": chapters, "overall": overall,
            "used": used, "dropped": dropped}


def rounded(result):
    def rnd(d):
        return {k: round(v, 2) for k, v in d.items()}
    return {**result, "chapters": {c: rnd(v) for c, v in result["chapters"].items()}, "overall": rnd(result["overall"])}


def to_markdown(result, products):
    head = "| Chapter | " + " | ".join(products) + " |\n|---|" + "---|" * len(products) + "\n"
    lines = [f"| {c} | " + " | ".join(f"{v[p]:.1f}" for p in products) + " |"
             for c, v in result["chapters"].items()]
    if result["overall"]:
        lines.append("| **Overall** | " + " | ".join(f"**{result['overall'][p]:.1f}**" for p in products) + " |")
    out = f"# Facts score ({result['mode']})\n\n{head}" + "\n".join(lines) + "\n\n## Rows not scored\n\n"
    if result["dropped"]:
        out += "| Row | Reason |\n|---|---|\n" + "".join(
            f"| {d['label']} | {d['reason']} |\n" for d in result["dropped"])
    else:
        out += "None.\n"
    return out


def split_cells(line):
    """Cells between the outer pipes, unstripped; ignores `\\|` and pipes inside backtick spans."""
    cells, cur, in_code, i = [], "", False, 0
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") and not body.endswith("\\|") else body
    while i < len(body):
        ch = body[i]
        if ch == "\\" and body[i + 1:i + 2] == "|":
            cur += "\\|"
            i += 1
        elif ch == "`":
            in_code = not in_code
            cur += ch
        elif ch == "|" and not in_code:
            cells.append(cur)
            cur = ""
        else:
            cur += ch
        i += 1
    return cells + [cur]


def unbold(cell):
    s = cell.strip()
    if len(s) > 4 and s.startswith("**") and s.endswith("**") and "**" not in s[2:-2]:
        return cell.replace(s, s[2:-2])
    return cell


def best_products(r, products, comparative):
    if not comparative:
        return [p for p in products if r["points"][p] == 1]
    vals = [r["values"][p] for p in products]
    best = max(vals) if r["dir"] == "up" else min(vals)
    return [p for p in products if r["values"][p] == best]


def bold(text, result, products):
    lines = text.split("\n")
    header = None
    facts = []
    for i, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            header = None
            continue
        cells = split_cells(line)
        if i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            header = [c.strip() for c in cells]
            continue
        m = DIR_RE.match(cells[0])
        if m and header:
            if len(cells) != len(header):
                sys.exit(f"bold: row '{cells[0][m.end():].strip()}' has {len(cells)} cells, header has {len(header)}")
            facts.append((i, cells[0][m.end():].strip(), header, cells))

    for i, _, header, cells in facts:
        for j, c in enumerate(cells):
            if j:
                cells[j] = unbold(c)

    comparative = result["mode"] == "comparative"
    for r in result["used"]:
        matches = [f for f in facts if f[1] == r["label"] or f[1].startswith(r["label"] + " [")]
        if len(matches) != 1:
            sys.exit(f"bold: label '{r['label']}' matches {len(matches)} rows in the plan, need exactly 1")
        i, _, header, cells = matches[0]
        absent = [p for p in products if p not in header]
        if absent:
            sys.exit(f"bold: row '{r['label']}' has no column for {', '.join(absent)}")
        for p in best_products(r, products, comparative):
            c = cells[header.index(p)]
            cells[header.index(p)] = f" **{c.strip()}** "
    for i, _, _, cells in facts:
        lines[i] = "|" + "|".join(cells) + "|"
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rows")
    parser.add_argument("--out", required=True)
    parser.add_argument("--md")
    parser.add_argument("--bold")
    args = parser.parse_args()

    with open(args.rows) as f:
        data = json.load(f)
    result = score(data)
    if args.bold:
        with open(args.bold) as f:
            text = f.read()
        text = bold(text, result, data["products"])
        with open(args.bold, "w") as f:
            f.write(text)
    out = {**rounded(result), "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    with open(args.out, "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    if args.md:
        with open(args.md, "w") as f:
            f.write(to_markdown(result, data["products"]))


if __name__ == "__main__":
    main()
