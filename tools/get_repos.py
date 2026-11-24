#!/usr/bin/env python3
"""Clone the repositories of a repos.yaml (vcstool format) at their pinned versions. Python standard library only.

    python3 docs/tools/get_repos.py docs/repos.yaml [more.yaml ...] [--dest .] [--base URL_OR_FOLDER]

--base: take every repository from <base>/<name> (a mirror folder on a lab server, or https://github.com/unicorn-racing)
instead of its url. An existing folder is left as it is (only its version is checked out when it is clean).
"""
import argparse
import os
import subprocess
import sys


def parse(path):
    """The small subset of YAML that repos.yaml uses: repositories: / <name>: / key: value."""
    repos, cur = {}, None
    for raw in open(path, encoding="utf-8"):
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip() or line.strip() == "repositories:":
            continue
        ind = len(line) - len(line.lstrip())
        key, _, val = line.strip().partition(":")
        if ind == 2 and not val.strip():
            cur = repos.setdefault(key.strip(), {})
        elif ind >= 4 and cur is not None:
            cur[key.strip()] = val.strip()
    return repos


def run(cmd, cwd=None):
    print("  $ " + " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--dest", default=".")
    ap.add_argument("--base", default="", help="mirror folder or URL prefix holding <name> for every repository")
    a = ap.parse_args()
    for f in a.files:
        for name, r in parse(f).items():
            url = r["url"]
            if a.base:
                b = a.base.rstrip("/")
                url = f"{b}/{name}" if (os.path.isdir(b) or not b.startswith(("http", "git@"))) else f"{b}/{name}.git"
            dst = os.path.join(a.dest, name)
            ver = r.get("version", "")
            print(f"[get_repos] {name} <- {url} @ {ver or 'default branch'}", flush=True)
            if not os.path.isdir(dst):
                run(["git", "clone", "-q", url, dst])
            elif subprocess.run(["git", "status", "--porcelain"], cwd=dst, capture_output=True, text=True).stdout.strip():
                print(f"  {dst} has local changes: left as it is")
                continue
            if ver:
                run(["git", "fetch", "-q", "--tags", "origin"], cwd=dst)
                run(["git", "-c", "advice.detachedHead=false", "checkout", "-q", ver], cwd=dst)
            if os.path.isfile(os.path.join(dst, ".gitmodules")):
                code = subprocess.run(["git", "submodule", "update", "--init", "--recursive", "-q"], cwd=dst).returncode
                if code:
                    print(f"  {name}: git submodule update failed ({code}); run it in {dst} when the submodule URLs are reachable")
            head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=dst, capture_output=True, text=True).stdout.strip()
            print(f"  {name}: {head}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
