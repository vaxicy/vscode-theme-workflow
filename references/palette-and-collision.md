# Palette and Collision

Sample colors from images with Pillow. Never estimate by eye.

## Sampling

- For horizontal swatch bands, scan a fixed y row across x.
- For vertical columns, scan a fixed x column across y.
- Merge pixels whose channels differ by no more than 8.
- Keep runs longer than 12 px.
- Record the exact hex values in `theme.config.json`.

## Distance

Use HSL-weighted distance:

- hue difference: 0.5 weight, circular over 360 degrees
- saturation difference: 0.3 weight
- lightness difference: 0.2 weight

Distance below 0.04 means clash. Distance above 0.045 is preferred.

## Scope

Compare against every `*-theme/themes/*.json` in the workspace. Exclude the target theme directory so the current build is not compared with itself.

When tuning, preserve hue and material first. Move the color by the smallest shift that clears the threshold. Cream, pale pink, and near-white bands are crowded; shift hue or material rather than only lightness.
