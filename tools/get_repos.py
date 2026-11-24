#!/usr/bin/env python3
"""Clone the repositories of a repos.yaml (vcstool format) at their pinned versions. Python standard library only.

    python3 docs/tools/get_repos.py docs/repos.yaml [more.yaml ...] [--dest .] [--base URL_OR_FOLDER]

The key under `repositories:` is the folder the repository is cloned into (under --dest); the repository's own name is
the last part of its url. Example: repos-stack.yaml clones racestack into `unicorn-rs/` and HMCL-UNIST/unicorn-racing-stack
into `unicorn-racing-stack/` next to it, the layout racestack's build expects.

--base: take every repository from <base>/<repository name> (a mirror folder on a lab server, or
https://github.com/unicorn-racing) instead of its url. A repository that is not under --base (e.g. one of another
organization) is taken from its url. An existing folder is left as it is (only its version is checked out when it is clean).
Folders are made as real folders; do not replace them with symlinks (racestack's docker/run.sh mounts the parent folder).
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


def repo_name(url):
    """github.com/org/racestack.git -> racestack"""
    return url.rstrip("/").rsplit("/", 1)[-1].rsplit(":", 1)[-1].removesuffix(".git")


def reachable(url):
    if os.path.isdir(url):
        return True
    r = subprocess.run(["git", "ls-remote", "-q", "--heads", url], capture_output=True, text=True,
                       env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
    return r.returncode == 0


def run(cmd, cwd=None):
    print("  $ " + " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--dest", default=".")
    ap.add_argument("--base", default="", help="mirror folder or URL prefix holding <repository name> (else the url is used)")
    a = ap.parse_args()
    bad = 0
    for f in a.files:
        for name, r in parse(f).items():
            url = r["url"]
            if a.base:
                b = a.base.rstrip("/")
                rn = repo_name(url)
                cand = f"{b}/{rn}" if (os.path.isdir(b) or not b.startswith(("http", "git@"))) else f"{b}/{rn}.git"
                if reachable(cand):
                    url = cand
                else:
                    print(f"[get_repos] {rn} is not under {b}: taking it from {url}", flush=True)
            dst = os.path.join(a.dest, name)
            old = os.path.join(a.dest, repo_name(r["url"]))
            if old != dst and os.path.isdir(old) and not os.path.isdir(dst):
                print(f"  note: {old} is an older checkout of the same repository; this file wants it in {dst} "
                      f"(`mv {old} {dst}` keeps its build)", flush=True)
            ver = r.get("version", "")
            print(f"[get_repos] {name} <- {url} @ {ver or 'default branch'}", flush=True)
            if not os.path.isdir(dst):
                run(["git", "clone", "-q", url, dst])
            elif subprocess.run(["git", "status", "--porcelain"], cwd=dst, capture_output=True, text=True).stdout.strip():
                print(f"  {dst} has local changes: left as it is")
                continue
            if ver:
                run(["git", "fetch", "-q", "--tags", "origin"], cwd=dst)
                try:
                    run(["git", "-c", "advice.detachedHead=false", "checkout", "-q", ver], cwd=dst)
                except subprocess.CalledProcessError:
                    print(f"  ERROR {name}: version {ver} is not in {url} (not pushed yet?); {dst} is left on its default branch")
                    bad += 1
                    continue
            if os.path.isfile(os.path.join(dst, ".gitmodules")):
                code = subprocess.run(["git", "submodule", "update", "--init", "--recursive", "-q"], cwd=dst).returncode
                if code:
                    print(f"  {name}: git submodule update failed ({code}); run it in {dst} when the submodule URLs are reachable")
            head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=dst, capture_output=True, text=True).stdout.strip()
            print(f"  {name}: {head}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
