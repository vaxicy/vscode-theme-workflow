# VS Code Theme Workflow

> Give it a color card and get a finished VS Code theme extension — Light and Dark variants, 144 UI colors each, real editor screenshots, a bilingual README, a validated VSIX, and a pushed GitHub repo. Eight staged steps with two confirmation points.

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skills-skill-blue.svg" alt="Agent Skills">
  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Pillow-required-orange.svg" alt="Pillow">
  <img src="https://img.shields.io/badge/vsce-required-orange.svg" alt="vsce">
  <img src="https://img.shields.io/badge/gh%20CLI-required-orange.svg" alt="gh CLI">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT">
</p>

**English** | [简体中文](README.zh-CN.md)

An **Agent Skill** built for one job: you show it a color card, and it turns that card into a complete VS Code theme extension. It runs the whole production line — palette sampling, clash check, two-word naming, flat logo candidates, 144-color Light/Dark theme JSON, real VS Code screenshots, a bilingual README, validation, VSIX packaging and a GitHub push. It also repairs an existing GPT-made or stale theme.

One clone, four hosts: **WorkBuddy**, **CodeBuddy**, Claude Code and Codex all read the same `SKILL.md` + `scripts/` + `references/` folder.

---

## From a color card to a theme

| You give | You get |
|---|---|
| A color card / palette image you like (screenshot, PNG, or hex values). One card = one variant. | A VS Code theme whose editor, title bar, side bar, status bar, buttons, activity bar and accent colors come from that card — 144 UI colors per variant. |
| Two quick decisions: a folder name and a logo candidate. | Light + Dark variants, a flat 128×128 logo, real editor screenshots, a bilingual README, a validated VSIX and a GitHub repo. |

> **Real screenshots, not mocks.** Every variant is captured from an actual VS Code window running the built theme, and its title bar / activity bar pixels are checked against the theme JSON. A screenshot narrower than 1000 px is treated as failed and recaptured.

---

## Install

### One command, every host on the machine

```bash
git clone https://github.com/vaxicy/vscode-theme-workflow.git
cd vscode-theme-workflow
py -3 install.py
```

`install.py` probes the skill directories that exist on this machine and links into all of them:

```text
skill   : /path/to/vscode-theme-workflow
command : install (link)

  workbuddy  WorkBuddy       link  ~/.workbuddy/skills/vscode-theme-workflow
  codebuddy  CodeBuddy       link  ~/.codebuddy/skills/vscode-theme-workflow
  claude     Claude Code     link  ~/.claude/skills/vscode-theme-workflow
  codex      OpenAI Codex    link  ~/.codex/skills/vscode-theme-workflow
```

Default mode is **`link`** (Windows directory junction / POSIX symlink), so the clone stays the single source of truth — one `git pull` updates every host at once. `--copy` writes independent copies instead; if a host cannot hold a link the installer falls back to a copy and says so.

To install only the two main hosts:

```bash
py -3 install.py --hosts workbuddy,codebuddy
```

| Flag | Effect |
|---|---|
| `--hosts workbuddy,codebuddy` | Only these hosts (choices: `workbuddy`, `codebuddy`, `claude`, `codex`) |
| `--copy` | Independent copies rather than links |
| `--mode link\|copy` | Explicit mode; `link` is the default |
| `--list` | Show what was detected, change nothing |
| `--dry-run` | Print the plan without writing |
| `--uninstall` | Remove the skill from the selected hosts |
| `--force` | Replace a destination that holds something else |

A destination that already holds this skill is replaced. A destination that holds something else is left alone and reported — `--force` overrides that. Restart the host afterwards so it rescans its skills folder.

### Host skill directories

| Host | User level | Project level |
|---|---|---|
| WorkBuddy | `~/.workbuddy/skills/` | `.workbuddy/skills/` |
| CodeBuddy | `~/.codebuddy/skills/` | `.codebuddy/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `$CODEX_HOME/skills/` (default `~/.codex/skills/`) | `.codex/skills/` |

⚠️ Folder name must equal the `name` field in `SKILL.md` (`vscode-theme-workflow`). If you rename the folder, update the frontmatter too.

### Manual install (Windows, no admin rights)

```powershell
cmd /c mklink /J "%USERPROFILE%\.workbuddy\skills\vscode-theme-workflow" "C:\src\vscode-theme-workflow"
cmd /c mklink /J "%USERPROFILE%\.codebuddy\skills\vscode-theme-workflow" "C:\src\vscode-theme-workflow"
```

On macOS / Linux use `ln -s <source> <destination>`. WorkBuddy and CodeBuddy discover the skill from the folder directly; Claude Code and Codex can also use the entry lines in `adapters/`.

### Requirements

```bash
py -3 -m pip install pillow
npm install -g @vscode/vsce
```

- Python 3.10+ with Pillow (developed on 3.14). On Windows, `py -3` is reliable when the `python` alias is broken.
- Node.js with `vsce` on PATH, for packaging the VSIX.
- `gh` CLI authenticated with GitHub — used for repo creation and push.
- A local VS Code installation with the bundled capture script, for real screenshots.

---

## What the skill does

The workflow is deliberately staged. Do not collapse stages. Eight steps, two of them stop for a user decision.

| Stage | Deliverable | Stops? |
|---|---|---|
| 1. Input & palette sampling | Classified request, exact hex values per card, compact band table | — |
| 2. Clash check | Nearest-neighbor distances against every `*-theme/themes/*.json` | — |
| 3. Naming | Four two-word `<word>-<word>-theme` names, one recommended | ✅ choose a name |
| 4. Scaffold & logo candidates | Theme folder from templates, 6 flat code-drawn logo candidates (light/dark contact sheets) | ✅ choose a logo |
| 5. Build variants | Selected logo, `package.json`, Light + Dark theme JSON with 144 colors each, identity-key collision recheck | — |
| 6. Screenshots & demo | Demo project retargeted, one real VS Code window per variant, pixel checks | — |
| 7. README & validation | Bilingual README with logo, badges and screenshots; `validate_theme.py` passes | — |
| 8. Package & push | `vsce` VSIX, `vaxicy/<slug>` repo, commit and push | — |

Nothing is built — no theme JSON, screenshots, README, VSIX or GitHub repo — before the logo is selected.

Each theme is driven by `<theme-dir>/theme.config.json`: palette, variant names, collision settings, logo selection, GitHub slug and VSIX path all live there. Host-specific paths are never hardcoded into scripts.

### GPT theme repair

When the user hands over an existing GPT-made or stale theme, the skill inspects `package.json`, README, screenshots, assets, demo, remote and LICENSE first, then fixes stale demo content, duplicates variants, missing variants, wrong remote, LICENSE title and description. It repackages only when asked or when the theme itself is new.

Read `references/gpt-theme-repair.md` for the full checklist.

---

## Hard rules

- Card count defines variant count unless the user overrides it.
- Naming and logo are separate confirmation gates; a numeric answer is read from the most recent option list.
- Every theme ships both a Light and a Dark variant.
- 144 UI colors per variant, unless repairing a GPT theme with a different documented baseline.
- Screenshots come from real VS Code windows, never mock images; a sub-1000 px capture is a failure.
- README images use relative paths; no separate banner unless requested.
- Color sampling and distance checks use measured values via `py -3`, never visual estimates.
- Push only after validation passes.

Recurring defects and wording rules are documented in `references/` (see below).

---

## Layout

```text
vscode-theme-workflow/
├── SKILL.md                       skill definition: triggers + mandatory 8 stages
├── install.py                     one-command installer for every host on the machine
├── README.md / README.zh-CN.md    this document
├── LICENSE                        MIT
├── adapters/
│   ├── AGENTS.md.snippet          Codex entry line
│   └── CLAUDE.md.snippet          Claude Code entry line
├── assets/templates/              theme config, build/validate/capture/icon scripts,
│   │                              README & demo-project templates, git/vscode ignore templates
├── references/                    palette & collision, naming, user preferences, logo
│   │                              candidates, theme build, screenshots & README,
│   │                              GPT repair, release checklist
└── scripts/
    ├── sample_palette.py          sample exact hex values from color cards
    ├── check_collision.py         measure color distance against the theme library
    ├── init_theme.py              scaffold a theme folder from templates
    ├── generate_logo_candidates.py  6 flat transparent logo candidates + contact sheets
    ├── export_icon.py             export the chosen logo to the icon sizes
    ├── run_project_step.py        run a project-local build step
    ├── validate_theme.py          validate colors, screenshots, manifest, version
    └── package_release.py         build the VSIX via vsce
```

## License

MIT — see [LICENSE](LICENSE). Generated themes keep their own license as written into each theme folder by `init_theme.py`.
