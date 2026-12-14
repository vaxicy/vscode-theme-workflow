#!/usr/bin/env python3
"""Generate logo candidates for a scaffolded theme.

Usage:
    py -3 generate_logo_candidates.py <theme-dir>
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets/templates/generate-icon-candidates.py.template"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("theme_dir")
    args = ap.parse_args()
    root = Path(args.theme_dir).resolve()
    script = root / "scripts/generate-icon-candidates.py"
    if not script.exists():
        if not TEMPLATE.exists():
            raise SystemExit("missing logo template: " + str(TEMPLATE))
        script.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(TEMPLATE, script)
        print("copied starter logo template; edit its palette before trusting candidates")
    return subprocess.run([sys.executable, str(script)], cwd=root).returncode


if __name__ == "__main__":
    raise SystemExit(main())
