# Theme Build

## Baseline

Each variant normally carries 144 UI colors plus matching syntax and semantic tokens. If a GPT-made theme uses a different baseline, preserve its structure and document the difference.

## Identity keys

Always define these explicitly per variant:

- editor background
- title bar background
- side bar background
- status bar background
- button background
- activity bar background
- accent / focus border
- foreground and muted foreground

## Package

`package.json` is generated from `theme.config.json`. Keep:

- publisher `lilinhuang`
- version `1.0.0`
- `contributes.themes` entries for every variant
- repo URL
- keywords
- gallery banner

## Collision gate

After building, run the keyed collision checker. Every identity key should be at least 0.04 from its nearest neighbor in the library. Fix failures before screenshots.

## Templates

`init_theme.py` copies templates from `assets/templates` into a new theme directory and substitutes placeholders from `theme.config.json`.
