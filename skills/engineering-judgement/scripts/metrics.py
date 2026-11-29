#!/usr/bin/env python3
"""Count size, tests, habits, CI and churn per repo from a MANIFEST.tsv. Read-only on the target."""
import argparse
import json
import os
import re
import subprocess
from collections import Counter
from datetime import datetime, timezone

from manifest import git, is_repo

SKIP_DIRS = {"node_modules", ".git", "dist", "build", "coverage", ".next", "out", ".turbo", ".cache",
             "vendor", ".venv", "__pycache__"}
CODE_EXT = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".java", ".kt", ".cs", ".go", ".vue", ".groovy"}
JS_EXT = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"}
COUNTED_EXT = JS_EXT | {".py"}
STYLE_EXT = {".css", ".scss", ".sass", ".less"}
MARKUP_EXT = {".html"}

TEST_RE = re.compile(r"(\.spec\.|\.test\.|(^|/)(__tests__|tests?|e2e|cypress|playwright|integration-tests?)/"
                     r"|(^|/)test_[^/]*\.py$|_test\.py$)", re.I)
E2E_RE = re.compile(r"(^|/)(e2e|cypress|playwright)(/|\.|-)|\.e2e[-.]|\.cy\.", re.I)
GEN_RE = re.compile(r"(\.min\.js$|\.d\.ts$|\.generated\.|(^|/)generated/|\.map$|(^|/)migrations?/)", re.I)
CONFIG_RE = re.compile(r"(^|/)(scripts?|config|tools?)/|\.config\.(js|ts|mjs|cjs)$|(^|/)(seed|seeds|seeders)/", re.I)
INTEGRATION_RE = re.compile(r"integration|\.int\.|\.api\.|supertest|request\(app", re.I)

SIGNALS = {
    "console_log": re.compile(r"\bconsole\.(log|debug|info)\("),
    "commented_code": re.compile(r"^\s*//\s*(const|let|var|if|for|return|await|import|export|function|\w+\(|\w+\.\w+\(|\}|\{)",
                                 re.M),
    "lint_disable": re.compile(r"eslint-disable"),
    "empty_catch": re.compile(r"catch\s*(\([^)]*\))?\s*\{\s*\}"),
}
JS_CASE = re.compile(r"(?<![\w.])(it|test)(\.(only|each))*(\([^)]*\))?\s*\(\s*['\"`]")
JS_ASSERT = re.compile(r"(?<![\w.])expect\(")
PY_CASE = re.compile(r"^\s*(async\s+)?def test_", re.M)
PY_ASSERT = re.compile(r"^\s*assert\b|\bself\.assert\w*\(", re.M)
DOCKER_INSTALL = re.compile(r"^\s*RUN\b.*\b(npm|yarn|pnpm|pip3?|apt-get|apk|gem)\s+(install|add|i)\b", re.I | re.M)
DOCKER_USER = re.compile(r"^\s*USER\s+(\S+)", re.I | re.M)
OTHER_CI = re.compile(r"^(jenkinsfile.*|\.gitlab-ci\.ya?ml|azure-pipelines\.ya?ml|bitbucket-pipelines\.ya?ml)$", re.I)


def walk(repo):
    for dp, dns, fns in os.walk(repo):
        dns[:] = sorted(d for d in dns if d not in SKIP_DIRS and (not d.startswith(".") or d == ".github"))
        for f in sorted(fns):
            yield os.path.join(dp, f)


def code_lines(lines, ext):
    kept, in_block = [], False
    hash_comments, slash_comments = ext == ".py", ext in CODE_EXT - {".py"} | STYLE_EXT
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if in_block:
            in_block = "*/" not in s
            continue
        if slash_comments and s.startswith("/*"):
            in_block = "*/" not in s
            continue
        if (slash_comments and s.startswith("//")) or (hash_comments and s.startswith("#") and not s.startswith("#!")):
            continue
        kept.append(line)
    return kept


def classify(rel, ext):
    if ext in STYLE_EXT:
        return "style"
    if ext in MARKUP_EXT:
        return "markup"
    if GEN_RE.search(rel):
        return None
    if TEST_RE.search(rel):
        return "test"
    if CONFIG_RE.search(rel):
        return "config"
    return "app"


def test_kind(rel, text):
    if E2E_RE.search(rel):
        return "e2e"
    return "integration" if INTEGRATION_RE.search(rel + text[:3000]) else "unit"


def scan_dockerfile(text):
    users = DOCKER_USER.findall(text)
    return bool(DOCKER_INSTALL.search(text)), bool(users) and users[-1].split(":")[0] not in ("root", "0")


def gh_runs(slug):
    try:
        r = subprocess.run(["gh", "run", "list", "-R", slug, "--limit", "20", "--json", "conclusion,event,headBranch"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            return None, "gh run list failed: " + (r.stderr.strip().splitlines() or ["no output"])[0]
        return json.loads(r.stdout or "[]"), None
    except (OSError, ValueError) as e:
        return None, f"gh run list failed: {e}"


def churn(path):
    out = git(path, "log", "--since=90.days", "--format=", "--name-only")
    if out is None:
        return None
    return [[p, n] for p, n in Counter(l for l in out.splitlines() if l).most_common(10)]


def analyze_repo(path, gh_slug=None):
    loc = dict.fromkeys(("app", "test", "style", "markup", "config"), 0)
    langs, app_langs, kinds = Counter(), Counter(), Counter()
    files_app = files_over_500 = test_files = test_cases = assertions = 0
    js_app_text, js_app_loc = [], 0
    workflows = other_ci = dockerfiles = installs = nonroot = 0
    for p in walk(path):
        rel = os.path.relpath(p, path).replace(os.sep, "/")
        base, ext = os.path.basename(p), os.path.splitext(p)[1].lower()
        if rel.startswith(".github/workflows/") and ext in (".yml", ".yaml"):
            workflows += 1
        if OTHER_CI.match(base):
            other_ci += 1
        if base.lower().startswith("dockerfile") or ext == ".dockerfile":
            with open(p, errors="ignore") as f:
                installed, user = scan_dockerfile(f.read())
            dockerfiles, installs, nonroot = dockerfiles + 1, installs + installed, nonroot + user
        if ext not in CODE_EXT | STYLE_EXT | MARKUP_EXT:
            continue
        with open(p, errors="ignore") as f:
            text = f.read()
        lines = text.splitlines()
        if len(lines) > 20000:
            continue
        cat = classify(rel, ext)
        if cat is None:
            continue
        code = code_lines(lines, ext)
        n = len(code)
        loc[cat] += n
        if ext in CODE_EXT:
            langs[ext] += n
        if cat == "app" and ext in CODE_EXT:
            files_app += 1
            files_over_500 += n > 500
            app_langs[ext] += n
            if ext in JS_EXT:
                js_app_text.append(text)
                js_app_loc += n
        elif cat == "test" and ext in CODE_EXT:
            test_files += 1
            kinds[test_kind(rel, text)] += 1
            body = "\n".join(code)
            if ext in JS_EXT:
                test_cases += len(JS_CASE.findall(body))
                assertions += len(JS_ASSERT.findall(body))
            elif ext == ".py":
                test_cases += len(PY_CASE.findall(body))
                assertions += len(PY_ASSERT.findall(body))

    notes = []
    tests = {"test_files": test_files, "test_cases": test_cases, "assertions": assertions,
             "kinds": {k: kinds.get(k, 0) for k in ("unit", "integration", "e2e")}}
    other = {e: n for e, n in app_langs.items() if e not in COUNTED_EXT}
    if sum(other.values()) > sum(n for e, n in app_langs.items() if e in COUNTED_EXT):
        tests.update(test_cases=None, assertions=None, reason="no counter for " + ", ".join(sorted(other)))
        notes.append("tests: " + tests["reason"])

    if js_app_loc:
        signals = {k: round(1000 * sum(len(rx.findall(t)) for t in js_app_text) / js_app_loc, 2)
                   for k, rx in SIGNALS.items()}
        signals_reason = None
    else:
        signals, signals_reason = None, "no TS/JS source lines"
        notes.append("signals_per_1000: " + signals_reason)

    ci = {"github_workflows": workflows, "other_ci_files": other_ci, "runs": None, "runs_reason": "not requested"}
    if gh_slug:
        ci["runs"], ci["runs_reason"] = gh_runs(gh_slug)

    top = churn(path) if is_repo(path) else None
    if top is None:
        notes.append("churn_90d_top: not a git repo")

    return {
        "loc": loc, "languages": dict(sorted(langs.items())),
        "app_languages": dict(sorted(app_langs.items())), "files_app": files_app, "files_over_500": files_over_500,
        "tests": tests, "signals_per_1000": signals, "signals_reason": signals_reason, "ci": ci,
        "infra": {"dockerfiles": dockerfiles, "install_in_dockerfile": installs,
                  "run_as_non_root": (nonroot == dockerfiles) if dockerfiles else None},
        "churn_90d_top": top, "notes": notes,
    }


def totals(repos):
    t = {"loc": dict.fromkeys(("app", "test", "style", "markup", "config"), 0), "files_app": 0, "files_over_500": 0,
         "tests": dict.fromkeys(("test_files", "test_cases", "assertions"), 0), "nulls_skipped": []}
    for name, r in repos.items():
        for k in t["loc"]:
            t["loc"][k] += r["loc"][k]
        for k in ("files_app", "files_over_500"):
            t[k] += r[k]
        for k in t["tests"]:
            if r["tests"][k] is None:
                t["nulls_skipped"].append(f"{name}.tests.{k}")
            else:
                t["tests"][k] += r["tests"][k]
    return t


def read_manifest(path):
    with open(path) as f:
        rows = [line.rstrip("\n").split("\t") for line in f][1:]
    return [(r[0], r[1]) for r in rows if len(r) >= 2]


def row(label, loc, files_app, over, tests):
    cells = [loc[k] for k in ("app", "test", "style", "markup", "config")] + [files_app, over]
    cells += [tests[k] for k in ("test_files", "test_cases", "assertions")]
    return "| " + " | ".join([label] + ["n/a" if c is None else str(c) for c in cells]) + " |"


def summary(data):
    head = "| repo | app | test | style | markup | config | app files | over 500 | test files | cases | assertions |"
    out = ["Size and test counts per repo (lines exclude blanks and comments); n/a means not countable.", ""]
    for product, repos in data["repos"].items():
        t = data["totals"][product]
        label = "total (nulls skipped)" if t["nulls_skipped"] else "total"
        out += [f"### {product}", "", head, "|" + "---|" * 11]
        out += [row(n, r["loc"], r["files_app"], r["files_over_500"], r["tests"]) for n, r in repos.items()]
        out += [row(label, t["loc"], t["files_app"], t["files_over_500"], t["tests"]), ""]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--gh-repo-prefix")
    args = parser.parse_args()

    repos = {}
    for product, repo in read_manifest(args.manifest):
        slug = f"{args.gh_repo_prefix}/{repo}" if args.gh_repo_prefix else None
        repos.setdefault(product, {})[repo] = analyze_repo(os.path.join(args.root, product, repo), slug)
    data = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "repos": repos,
            "totals": {p: totals(r) for p, r in repos.items()}}
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "metrics.json"), "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    with open(os.path.join(args.out, "metrics-summary.md"), "w") as f:
        f.write(summary(data))


if __name__ == "__main__":
    main()
