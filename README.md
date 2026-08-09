# BranchJanitor

Safe stale/merged local-branch cleanup. Always scans and shows merged (safe) vs unmerged (keep)
before deleting. Deletion is opt-in, single-repo only, and only removes branches merged into base.
Stdlib only (git).

```bash
python3 branch_janitor.py [REPO]              # report (default cwd)
python3 branch_janitor.py --all --root PATH   # report across all repos (never deletes)
python3 branch_janitor.py [REPO] --delete     # delete merged branches (after showing)
```
Never deletes: base, current, main/master/develop/dev/release, or unmerged. `--delete` is refused with `--all`.
