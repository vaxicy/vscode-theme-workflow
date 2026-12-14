#!/usr/bin/env python3
"""Remove an old VSIX, package a fresh one, and print push commands.

Usage:
    py -3 package_release.py <theme-dir>
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("theme_dir")
    ap.add_argument("--vsce", default="vsce")
    args = ap.parse_args()

    root = Path(args.theme_dir).resolve()
    cfg = json.loads((root / "theme.config.json").read_text(encoding="utf-8"))
    out = Path(cfg.get("vsix", {}).get("out", f"../{cfg['name']}-{cfg['version']}.vsix"))
    if not out.is_absolute():
        out = (root / out).resolve()

    if out.exists():
        out.unlink()
    env = dict(os.environ)
    env["PATH"] = env.get("PATH", "") + r";C:\Program Files\nodejs"
    result = subprocess.run([args.vsce, "package", "--out", str(out)], cwd=root, env=env)
    if result.returncode:
        return result.returncode

    subprocess.run([ "py", "-3", str(root / "scripts/validate.py")], cwd=root, check=True)
    branch = subprocess.run(["git", "-C", str(root), "branch", "--show-current"],
                            text=True, capture_output=True, check=True).stdout.strip()
    print("VSIX", out)
    print("Push with:")
    print("  git -C \"%s\" add -A" % root)
    print("  git -C \"%s\" commit -m <message>" % root)
    print("  git -C \"%s\" push origin %s" % (root, branch))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
