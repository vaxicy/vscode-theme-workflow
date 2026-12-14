#!/usr/bin/env python3
"""Scaffold a VS Code theme project from the bundled templates.

Usage:
    py -3 init_theme.py <theme-dir> [--config theme.config.json]

The config is copied to <theme-dir>/theme.config.json when it does not exist.
Template placeholders are substituted from that config.
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
TEMPLATES = SKILL / "assets" / "templates"

VARIANT_FIELDS = [
    "bg", "chrome", "chrome_inactive", "sidebar", "sidebar_hdr",
    "panel", "tabs", "activity", "fg", "fg_dim", "fg_faint", "border",
    "hover", "sel", "sel_inactive", "line_hl", "line_hl_border", "accent",
    "accent_hi", "accent_lo", "accent_fg", "widget", "widget_border", "input",
]


def py_value(value):
    if isinstance(value, bool):
        return "True" if value else "False"
    return json.dumps(value, ensure_ascii=False)


def variants_block(variants: list[dict]) -> str:
    parts = ["VARIANTS = {"]
    for v in variants:
        items = [f'dark={py_value(v["dark"])}', f'label={py_value(v["label"])}']
        for field in VARIANT_FIELDS:
            items.append(f'{field}={py_value(v.get(field, "#FFFFFF"))}')
        parts.append(f'    "{v["slug"]}": dict(')
        parts.append("        " + ", ".join(items) + "),")
    parts.append("}")
    parts.append("")
    return "\n".join(parts)


def variants_list(variants: list[dict]) -> str:
    items = ", ".join(f'("{v["slug"]}", {py_value(v["label"])})' for v in variants)
    return "[" + items + "]"


def replacements(cfg: dict) -> dict[str, str]:
    variants = cfg.get("variants", [])
    return {
        "__NAME__": cfg["name"],
        "__SLUG__": cfg["slug"],
        "__DISPLAY__": cfg["displayName"],
        "__DESCRIPTION__": cfg.get("description", ""),
        "__WORK_NAME__": cfg.get("workName", cfg["slug"] + "-demo"),
        "__REPO__": cfg.get("repo", ""),
        "__PUBLISHER__": cfg.get("publisher", "lilinhuang"),
        "__VERSION__": cfg.get("version", "1.0.0"),
        "__LICENSE__": cfg.get("license", "Non-Commercial License"),
        "__BANNER_COLOR__": cfg.get("galleryBanner", {}).get("color", "#302C27"),
        "__BANNER_THEME__": cfg.get("galleryBanner", {}).get("theme", "dark"),
        "__SELECTED__": cfg.get("logo", {}).get("selected", "01"),
        "__VARIANTS_BLOCK__": variants_block(variants),
        "__VARIANTS_LIST__": variants_list(variants),
        "__VARIANT_NAMES__": ", ".join(v["slug"] for v in variants),
        "__VARIANT_COUNT__": str(len(variants)),
    }


def copy_template(name: str, dest: Path, repl: dict[str, str]) -> None:
    src = TEMPLATES / name
    if not src.exists():
        return
    text = src.read_text(encoding="utf-8")
    for key, value in repl.items():
        text = text.replace(key, value)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("theme_dir", help="theme project directory to create")
    ap.add_argument("--config", help="source config; defaults to bundled template")
    args = ap.parse_args()

    theme_dir = Path(args.theme_dir).expanduser().resolve()
    theme_dir.mkdir(parents=True, exist_ok=True)

    config_dest = theme_dir / "theme.config.json"
    if args.config:
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
        if not config_dest.exists():
            shutil.copyfile(args.config, config_dest)
    elif config_dest.exists():
        cfg = json.loads(config_dest.read_text(encoding="utf-8"))
    else:
        text = (TEMPLATES / "theme.config.template.json").read_text(encoding="utf-8")
        config_dest.write_text(text, encoding="utf-8")
        cfg = json.loads(text)

    repl = replacements(cfg)
    for name in (
        "build-theme.py.template",
        "capture-real-screenshots.py.template",
        "validate.py.template",
        "generate-icon.py.template",
        "generate-icon-candidates.py.template",
        "README.template.md",
        "CHANGELOG.template.md",
        ".gitignore.template",
        ".vscodeignore.template",
    ):
        out_name = name[:-9] if name.endswith(".template") else name
        copy_template(name, theme_dir / out_name, repl)

    demo_src = TEMPLATES / "demo-project"
    demo_dst = theme_dir / "scripts" / "demo-project"
    if demo_src.exists() and not demo_dst.exists():
        shutil.copytree(demo_src, demo_dst)

    (theme_dir / "scripts").mkdir(exist_ok=True)
    (theme_dir / "themes").mkdir(exist_ok=True)
    (theme_dir / "assets").mkdir(exist_ok=True)
    print("scaffolded", theme_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
