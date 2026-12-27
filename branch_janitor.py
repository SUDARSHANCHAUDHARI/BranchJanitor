#!/usr/bin/env python3
"""
branch_janitor.py — BranchJanitor (SudarshanTechLabs)

Safe stale/merged local-branch cleanup. ALWAYS scans and shows two lists (merged = safe,
unmerged = keep) before anything is deleted. Deletion is opt-in, single-repo only, and only
ever removes branches merged into the base — never "not main". Stdlib only (git).

Guardrails (from the 196-branch incident):
  * default is report-only (scan → show)
  * --delete works on ONE repo, never with --all
  * never deletes: base branch, current branch, main/master/develop/dev/release/*, unmerged

Usage:
  python3 branch_janitor.py [REPO]           # report merged vs unmerged (default cwd)
  python3 branch_janitor.py --all --root PATH  # report across all repos (never deletes)
  python3 branch_janitor.py [REPO] --delete    # delete merged local branches (after showing)
"""
import os
import sys
import argparse
import subprocess
from pathlib import Path

PROTECTED = {"main", "master", "develop", "dev", "release", "HEAD"}
PROTECTED_PREFIXES = ("release/",)
PRUNE = {"node_modules", "build", ".gradle", "DerivedData", "Pods"}
W, B, DIM, G, Y, R = "\033[0m", "\033[1m", "\033[90m", "\033[32m", "\033[33m", "\033[31m"
ABOUT = ("\n  BranchJanitor v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. MIT License.\n  sunny.sudarshan@gmail.com\n")


def git(repo, args):
    return subprocess.run(["git", "-C", str(repo)] + args, capture_output=True, text=True).stdout


def base_branch(repo) -> str:
    # Local branch only (not a tag or remote ref named main). No main/master = no base:
    # never fall back to the current branch, or "merged" would mean merged into whatever is checked out.
    for b in ("main", "master"):
        if git(repo, ["rev-parse", "--verify", "--quiet", f"refs/heads/{b}"]).strip():
            return b
    return ""


def current_branch(repo) -> str:
    return git(repo, ["rev-parse", "--abbrev-ref", "HEAD"]).strip()


def is_protected(name: str) -> bool:
    return name in PROTECTED or name.startswith(PROTECTED_PREFIXES)


def branch_list(repo, merged: bool, base: str):
    flag = "--merged" if merged else "--no-merged"
    # Plain ref names: no "*"/"+" markers and no "(HEAD detached …)" line, unlike `git branch`.
    out = git(repo, ["for-each-ref", f"{flag}=refs/heads/{base}",
                     "--format=%(refname:lstrip=2)", "refs/heads/"])
    names = []
    for line in out.splitlines():
        name = line.strip()
        if name and name != base and not is_protected(name):
            names.append(name)
    return names


def analyze(repo: Path):
    base = base_branch(repo)
    cur = current_branch(repo)
    if not base:
        return base, cur, [], []
    merged = [b for b in branch_list(repo, True, base) if b != cur]
    unmerged = branch_list(repo, False, base)
    return base, cur, merged, unmerged


def find_repos(root: Path):
    repos = []
    for dp, dn, _ in os.walk(root):
        if (Path(dp) / ".git").exists():
            repos.append(Path(dp)); dn[:] = []; continue
        dn[:] = [d for d in dn if d not in PRUNE and not d.startswith(".")]
    return sorted(repos)


def report_repo(repo: Path):
    base, cur, merged, unmerged = analyze(repo)
    if not base:
        print(f"\n{B}  {repo.name}{W}  {Y}no local main/master branch: skipped (nothing will be deleted){W}")
        return merged
    print(f"\n{B}  {repo.name}{W}  {DIM}(base: {base}, on: {cur}){W}")
    print(f"  {G}merged (safe to delete): {len(merged)}{W}"
          + (("  " + ", ".join(merged)) if merged else ""))
    print(f"  {Y}unmerged (keep): {len(unmerged)}{W}"
          + ((" " + ", ".join(unmerged[:8]) + ("…" if len(unmerged) > 8 else "")) if unmerged else ""))
    return merged


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="BranchJanitor — safe merged-branch cleanup")
    ap.add_argument("repo", nargs="?", default=".")
    ap.add_argument("--all", action="store_true", help="report across all repos (never deletes)")
    ap.add_argument("--root", default=str(Path.cwd()), help="folder to scan with --all (default: current folder)")
    ap.add_argument("--delete", action="store_true", help="delete merged local branches (single repo only)")
    a = ap.parse_args()

    if a.all:
        if a.delete:
            print(f"{R}Refusing: --delete is not allowed with --all (mass-deletion guard).{W}")
            sys.exit(2)
        repos = find_repos(Path(a.root))
        total = 0
        for repo in repos:
            m = report_repo(repo)
            total += len(m)
        print(f"\n  {B}{total} merged branches across {len(repos)} repos.{W} "
              f"{DIM}Run per-repo with --delete to remove.{W}\n")
        return

    repo = Path(a.repo).resolve()
    if not (repo / ".git").exists():
        print(f"{R}not a git repo: {repo}{W}"); sys.exit(1)
    merged = report_repo(repo)
    if not a.delete:
        if merged:
            print(f"\n  {DIM}Re-run with --delete to remove the {len(merged)} merged branch(es).{W}\n")
        return
    if not merged:
        print(f"\n  {G}Nothing to delete.{W}\n"); return
    print(f"\n  Deleting {len(merged)} merged branch(es)…")
    for b in merged:
        r = subprocess.run(["git", "-C", str(repo), "branch", "-d", "--", b],
                           capture_output=True, text=True)
        ok = r.returncode == 0
        print(f"    {(G+'✓') if ok else (R+'✗')}{W} {b}" + ("" if ok else f"  {DIM}{r.stderr.strip()}{W}"))
    print()


if __name__ == "__main__":
    main()
