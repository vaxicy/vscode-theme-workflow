#!/usr/bin/env python3
"""Validate a generated theme project.

Usage:
    py -3 validate_theme.py <theme-dir>
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("theme_dir")
    args = ap.parse_args()
    root = Path(args.theme_dir).resolve()
    script = root / "scripts/validate.py"
    if not script.exists():
        raise SystemExit("missing " + str(script))
    return subprocess.run([sys.executable, str(script)], cwd=root).returncode


if __name__ == "__main__":
    raise SystemExit(main())
