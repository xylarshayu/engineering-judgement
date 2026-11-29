#!/usr/bin/env python3
"""List every <root>/<product>/<repo> directory with its git state."""
import argparse
import os
import subprocess

COLUMNS = ("product", "repo", "branch", "commit", "date")


def git(path, *args):
    result = subprocess.run(["git", "-C", path, *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def subdirs(path):
    return sorted(e.name for e in os.scandir(path) if e.is_dir() and not e.name.startswith("."))


def is_repo(path):
    top = git(path, "rev-parse", "--show-toplevel")
    return top is not None and os.path.realpath(top) == os.path.realpath(path)


def scan(root):
    rows = []
    for product in subdirs(root):
        for repo in subdirs(os.path.join(root, product)):
            path = os.path.join(root, product, repo)
            row = {"product": product, "repo": repo, "note": ""}
            if is_repo(path):
                row["branch"] = git(path, "rev-parse", "--abbrev-ref", "HEAD") or "-"
                row["commit"] = git(path, "rev-parse", "--short", "HEAD") or "-"
                row["date"] = git(path, "log", "-1", "--format=%cI") or "-"
            else:
                row.update(branch="-", commit="-", date="-", note="not a git repo")
            rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    with open(args.out, "w") as f:
        f.write("\t".join(COLUMNS) + "\n")
        for row in scan(args.root):
            f.write("\t".join(row[c] for c in COLUMNS) + "\n")


if __name__ == "__main__":
    main()
