<h1 align="center">BranchJanitor</h1>

<p align="center">Safe stale/merged local-branch cleanup</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Safe stale/merged local-branch cleanup. ALWAYS scans and shows two lists (merged = safe, unmerged = keep) before anything is deleted. Deletion is opt-in, single-repo only, and only ever removes branches merged into the base — never "not main". Stdlib only (git). Guardrails (from the 196-branch incident): * default is report-only (scan → show) * --delete works on ONE repo, never with --all * never deletes: base branch, current branch, main/master/develop/dev/release/*, unmerged

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="BranchJanitor screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/BranchJanitor.git
cd BranchJanitor
```

## Usage

```bash
python3 branch_janitor.py [REPO]           # report merged vs unmerged (default cwd)
python3 branch_janitor.py --all --root PATH  # report across all repos (never deletes)
python3 branch_janitor.py [REPO] --delete    # delete merged local branches (after showing)
```

## Requirements

- Python 3 (standard library only — no dependencies)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**BranchJanitor** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
