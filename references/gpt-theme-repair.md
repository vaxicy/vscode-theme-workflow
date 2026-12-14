# GPT Theme Repair

GPT-made themes often copy another theme's project and leave stale details.

## Inspection checklist

- `package.json`: display name, description, variants, publisher, version, repository.
- `README.md`: variant count, screenshot count, language wording, logo path.
- `assets/icon.png`: whether it is the correct logo.
- `store-assets/screenshots`: whether content belongs to the theme.
- `scripts/capture-real-screenshots.py`: `NAME`, `WORK_NAME`, `VARIANTS`.
- `scripts/demo-project`: whether demo text belongs to the theme.
- `LICENSE`: whether the title matches the theme.
- `git remote -v`: whether it points at the correct repository.

## Common repairs

- Rename Mid/Dark variants that are only copies; create distinct colors.
- Recapture all screenshots using the correct demo.
- Add missing variants to README, capture script, and validation.
- Replace machine-translated "切面" with "变体".
- Fix package description and LICENSE title.
- Repoint remote before pushing.

## Packaging rule

Only repackage when the user asks or when the theme itself is new. For pure README fixes, push online only.
