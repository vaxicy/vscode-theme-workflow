#!/usr/bin/env python3
"""Run a generated project script from a theme directory.

Usage:
    py -3 run_project_step.py <theme-dir> build|screenshots|validate|logo
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

STEPS = {
    "build": "scripts/build-theme.py",
    "screenshots": "scripts/capture-real-screenshots.py",
    "validate": "scripts/validate.py",
    "logo": "scripts/generate-icon-candidates.py",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("theme_dir")
    ap.add_argument("step", choices=sorted(STEPS))
    ap.add_argument("extra", nargs="*")
    args = ap.parse_args()

    root = Path(args.theme_dir).resolve()
    script = root / STEPS[args.step]
    if not script.exists():
        raise SystemExit("missing " + str(script))
    cmd = [sys.executable, str(script), *args.extra]
    return subprocess.run(cmd, cwd=root).returncode


if __name__ == "__main__":
    raise SystemExit(main())
