#!/usr/bin/env python3
"""Check VS Code theme colors against every theme in a workspace.

Usage:
    py -3 check_collision.py <theme-dir> [--workspace DIR]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DEFAULT_KEYS = [
    "editor.background", "titleBar.activeBackground", "sideBar.background",
    "statusBar.background", "button.background", "activityBar.background",
]


def hx(value: str) -> tuple[int, int, int]:
    h = value.lstrip("#")[:6]
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hsl(rgb: tuple[int, int, int]):
    r, g, b = (v / 255 for v in rgb)
    mx, mn = max(r, g, b), min(r, g, b)
    light = (mx + mn) / 2
    if mx == mn:
        return 0.0, 0.0, light
    d = mx - mn
    sat = d / (2 - mx - mn) if light > 0.5 else d / (mx + mn)
    if mx == r:
        hue = ((g - b) / d) % 6
    elif mx == g:
        hue = (b - r) / d + 2
    else:
        hue = (r - g) / d + 4
    return hue * 60, sat, light


def dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    h1, s1, l1 = hsl(a)
    h2, s2, l2 = hsl(b)
    dh = abs(h1 - h2)
    dh = min(dh, 360 - dh) / 180
    return dh * 0.5 + abs(s1 - s2) * 0.3 + abs(l1 - l2) * 0.2


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("theme_dir")
    ap.add_argument("--workspace", default=None)
    ap.add_argument("--threshold", type=float, default=0.04)
    args = ap.parse_args()

    theme_dir = Path(args.theme_dir).resolve()
    workspace = Path(args.workspace).resolve() if args.workspace else theme_dir.parent
    cfg_path = theme_dir / "theme.config.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8")) if cfg_path.exists() else {}
    slug = cfg.get("slug", theme_dir.name.replace("-theme", ""))
    keys = cfg.get("collision", {}).get("keys", DEFAULT_KEYS)

    rows = []
    for folder in sorted(workspace.glob("*-theme")):
        if folder.resolve() == theme_dir.resolve():
            continue
        name = folder.name.replace("-theme", "")
        for f in folder.glob("themes/*.json"):
            try:
                theme = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            colors = theme.get("colors", theme)
            for key, value in colors.items():
                if key in keys and isinstance(value, str) and value.startswith("#"):
                    rows.append((name, key, hx(value)))

    candidates = []
    for variant in cfg.get("variants", []):
        for key in keys:
            value = variant.get(key)
            if isinstance(value, str) and value.startswith("#"):
                candidates.append((variant.get("slug", "variant"), key, hx(value)))
    if not candidates:
        for f in theme_dir.glob("themes/*.json"):
            theme = json.loads(f.read_text(encoding="utf-8"))
            colors = theme.get("colors", theme)
            for key in keys:
                if key in colors and isinstance(colors[key], str):
                    candidates.append((f.stem, key, hx(colors[key])))

    worst = 9.0
    for label, key, rgb in candidates:
        near = min((dist(rgb, value), name, color_key) for name, color_key, value in rows)
        d, name, color_key = near
        worst = min(worst, d)
        flag = " <-- CLASH" if d < args.threshold else ""
        print("%-24s %-26s d=%.3f %s %s%s" %
              (label, key, d, name, color_key, flag))
    print("worst %.3f" % worst)
    return 0 if worst >= args.threshold else 1


if __name__ == "__main__":
    raise SystemExit(main())
