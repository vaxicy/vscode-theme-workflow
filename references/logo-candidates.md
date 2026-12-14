# Logo Candidates

Generate six candidates. Keep them flat, transparent, and code-drawn. Do not add outlines unless the user explicitly asks.

## Required outputs

```text
assets/logo-candidates/contact-light.png
assets/logo-candidates/contact-dark.png
assets/logo-candidates/inline-strip.png
assets/logo-candidates/01-name.png ... 06-name.png
```

## Design rules

- Render at 1024 px internally, export 256 px and 512 px icons after selection.
- Keep artwork inside a safe area of about 70 px on each side.
- Make each candidate readable at 32 px.
- Use colors sampled from the source cards.
- Do not reuse logos from other themes.
- Avoid cross-shaped branches, tiny scattered dots, and pale discs that create halos.
- When the theme has N variants, prefer a symbol with N natural elements when possible.

## Workflow

1. Generate candidates.
2. Inspect both contact sheets.
3. Fix weak candidates.
4. Present a table with number, graphic, meaning, 32 px result, dark-surface result, and note.
5. Recommend two or three.
6. Stop and wait for the user to choose a number.

Do not build theme files before the logo is selected.
