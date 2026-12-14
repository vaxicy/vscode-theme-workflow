---
name: vscode-theme-workflow
description: "Turn color cards into multi-variant VS Code themes: sample palette, clash check, two-word naming, logo candidates, 144-color theme JSON, real screenshots, bilingual README, VSIX packaging and GitHub push. Use when the user shows palette cards and wants a VS Code theme, asks if colors clash, asks for folder naming, wants a GPT-made theme polished, or asks to package/push a VS Code theme."
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
compatibility: Agent Skills spec; works in WorkBuddy, CodeBuddy, Claude Code and OpenAI Codex via install.py. SKILL.md is the single source of truth; adapters provide host-specific entry hints.
---

# VS Code Theme Workflow

## Overview

Encode a repeatable production line for VS Code themes. The primary input is one or more color cards. Produce a finished theme folder, real VS Code screenshots, a bilingual README, a validated VSIX, and a pushed GitHub repository.

Keep the workflow staged. Do not collapse stages unless the user explicitly asks. Each stage has a visible deliverable. Two stages require a user decision: naming and logo selection.

## When To Use

Trigger this skill when the user:

- Shows a palette card or several color cards and wants a VS Code theme.
- Asks whether a palette clashes with the existing theme library.
- Asks for a theme folder name using the two-word naming convention.
- Wants a GPT-made VS Code theme polished, packaged, or pushed.
- Asks to optimize a theme README, replace a logo, or recapture screenshots.
- Reports a stale theme defect: wrong demo content, wrong remote, missing variant, duplicate variants, missing screenshots, template LICENSE title, or a machine-translated word for "cut".

Do not use this skill for Chrome themes; use `chrome-theme-workflow`.

## Prerequisites

- Python 3.10+ with Pillow.
- Node.js and vsce available on PATH for packaging.
- gh CLI authenticated with GitHub.
- A local VS Code installation and the capture script from the bundled templates.
- All image sampling and color distance checks use `py -3`; do not rely on visual estimates.

## Core Inputs

Keep theme-specific data in `<theme-dir>/theme.config.json`. Use `assets/templates/theme.config.template.json` as the starting point. Store palette, variant names, collision settings, logo selection, GitHub slug, and VSIX output path there.

Never hardcode host-specific paths into scripts. Read paths from the config or from the current project directory.

## Mandatory Stage Sequence

### 1. Input classification and palette sampling

1. Classify the request as one of: new theme from color cards, GPT theme repair, existing theme update.
2. Count the source cards. The number of cards equals the number of variants unless the user explicitly overrides it.
3. Sample exact hex values from each image with `scripts/sample_palette.py`.
4. Preserve the sampled values in `theme.config.json`.
5. Report the sampled bands back to the user in a compact table.

Read `references/palette-and-collision.md`.

### 2. Clash check

1. Run `scripts/check_collision.py <theme-dir>` or use the bundled checker logic.
2. Compare each sampled color against all `*-theme/themes/*.json` under the workspace.
3. Report nearest neighbors and distances. Treat distance below 0.04 as a clash; 0.045+ is preferred.
4. If the user says collision does not matter, report the clashes and continue without tuning.
5. If tuning is required, search for the smallest color shift that reaches 0.04+ while preserving the source hue and material.
6. Never silently change the palette after the user has approved it.

Read `references/palette-and-collision.md`.

### 3. Naming

1. Propose four folder names using the two-word convention: `<word>-<word>-theme`.
2. Check existing `*-theme` directories before proposing names.
3. Avoid words already used by theme folders and avoid reusing obvious color words when a material or object word is available.
4. Provide `folder`, `displayName`, Chinese name, and the reason the words fit.
5. Recommend one option.
6. Stop and wait for the user to choose a name.

Read `references/naming-conventions.md` and `references/user-preferences.md`.

### 4. Scaffold and logo candidates

1. After a name is chosen, create the theme directory and copy the bundled templates with `scripts/init_theme.py`.
2. Generate six flat, code-drawn, transparent logo candidates with `scripts/generate_logo_candidates.py`.
3. Produce `contact-light.png`, `contact-dark.png`, and `inline-strip.png`.
4. Inspect readability at 32 px and on dark surfaces.
5. Fix candidates that disappear, touch the canvas edge, look like a placeholder, or lose the theme concept.
6. Deliver candidate paths and recommend two or three.
7. Stop and wait for the user to choose a logo number.

Do not build themes, screenshots, README, VSIX, or GitHub repositories before the logo is selected.

Read `references/logo-candidates.md`.

### 5. Build variants

1. Apply the selected logo with `scripts/export_icon.py`.
2. Fill `theme.config.json` with the final variant data.
3. Run the project's `scripts/build-theme.py` to generate all theme JSON files and `package.json`.
4. Keep 144 UI colors per variant unless repairing a GPT theme with a different baseline; in that case preserve its baseline and document it.
5. Re-run the collision check on identity keys: editor background, title bar, side bar, status bar, button, activity bar.
6. Fix any key below 0.04 before screenshots.

Read `references/theme-build.md`.

### 6. Screenshots and demo

1. Replace the demo project content with text related to the theme family.
2. Update the capture script's `NAME`, `WORK_NAME`, and `VARIANTS`.
3. Capture one real VS Code window per variant.
4. Treat a screenshot smaller than 1000 px wide as failed; recapture that variant alone.
5. Validate screenshot title bar and activity bar pixels against the theme JSON.
6. Never substitute mock images for real screenshots.

Read `references/screenshots-and-readme.md`.

### 7. README and validation

1. Write a bilingual README with the logo at the top, 5-6 badges, a variant table, all screenshots, install instructions, and a short tuning note.
2. Use the approved Chinese word for "variant" from `references/user-preferences.md`. Never use the machine-translated word for "cut".
3. Use relative image paths; never raw GitHub URLs.
4. Do not add a separate banner unless the user explicitly asks.
5. Correct the LICENSE title to the theme display name.
6. Run `scripts/validate_theme.py`.
7. Confirm color format, screenshot pixels, VSIX manifest, publisher, version, and theme count.

Read `references/screenshots-and-readme.md`.

### 8. Package and push

1. Remove an existing output VSIX before packaging to avoid safe-delete failures.
2. Run `vsce package --out <path>` from the theme directory.
3. Re-run validation with the VSIX present.
4. Create `vaxicy/<slug>.git` when missing.
5. Set the remote to the new repository before pushing.
6. Commit and push the current branch.
7. Report the VSIX path, GitHub URL, and commit hash.

Read `references/release-checklist.md`.

## GPT Theme Repair

When the user provides a GPT-made theme:

1. Inspect package.json, README, screenshots, assets, demo, remote, and LICENSE.
2. Fix stale demo content and recapture screenshots.
3. Fix duplicate variants; a renamed copy is not an independent variant.
4. Add missing variants to README, screenshots, and capture scripts.
5. Change the remote to the correct repository.
6. Correct LICENSE title and package description.
7. Only repackage when the user asks or when the theme itself is new.

Read `references/gpt-theme-repair.md`.

## Multi-Host Installation

The skill source directory stays under WorkBuddy skills. `install.py` links or copies it to four hosts:

- WorkBuddy: `~/.workbuddy/skills/vscode-theme-workflow/`
- CodeBuddy: `~/.codebuddy/skills/vscode-theme-workflow/`
- Claude Code: `~/.claude/skills/vscode-theme-workflow/`
- Codex: `$CODEX_HOME/skills/vscode-theme-workflow/`, default `~/.codex/skills/`

Commands:

```bash
py -3 install.py --list
py -3 install.py --dry-run
py -3 install.py
py -3 install.py --hosts workbuddy,codebuddy,claude,codex
py -3 install.py --copy
py -3 install.py --uninstall
```

Default mode is link: Windows junction or POSIX symlink. Fall back to copy when linking fails. Never overwrite a destination that contains a different skill. `install.py` verifies the SKILL.md `name` field before replacing anything.

## Hard Rules

- Palette card count defines variant count unless the user overrides it.
- Naming and logo are separate confirmation gates.
- A numeric answer must be interpreted from the most recent option list. When ambiguous, restate the options and ask.
- Do not create a theme before logo selection.
- Follow the Chinese wording rules in `references/user-preferences.md`.
- README images use relative paths.
- No banner unless requested.
- Screenshots must be real VS Code windows.
- GPT theme repair first checks for stale remote, demo, screenshot, and README content.
- Push only after validation passes.
