#!/usr/bin/env python3
"""Export the selected logo candidate as icon.png and icon-512.png."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from PIL import Image


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("theme_dir")
    args = ap.parse_args()

    root = Path(args.theme_dir).resolve()
    cfg = json.loads((root / "theme.config.json").read_text(encoding="utf-8"))
    selected = cfg.get("logo", {}).get("selected", "01")
    candidate_dir = root / cfg.get("logo", {}).get("candidateDir", "assets/logo-candidates")
    matches = sorted(candidate_dir.glob(selected + "-*.png"))
    if not matches:
        raise SystemExit("no candidate found for " + selected)
    src = Image.open(matches[0]).convert("RGBA")
    src.resize((256, 256), Image.LANCZOS).save(root / "assets/icon.png")
    src.resize((512, 512), Image.LANCZOS).save(root / "assets/icon-512.png")
    print("selected", matches[0].name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
