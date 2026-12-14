# Release Checklist

Before packaging:

- Theme JSON files generated for all variants.
- Collision check passed.
- Logo selected and exported to 256 px and 512 px.
- Screenshots captured and pixel-validated.
- README contains all variants and all screenshots.
- LICENSE title corrected.
- Package description and repository URL correct.

Packaging:

1. Remove an existing VSIX from the output path.
2. Run `vsce package --out <path>`.
3. Re-run validation with the VSIX present.
4. Confirm VSIX manifest, publisher, version, and theme count.

Pushing:

1. Check `git status`.
2. Check `git remote -v`.
3. Create `vaxicy/<slug>.git` if missing.
4. Commit all intended files.
5. Push the current branch.
6. Report VSIX path, GitHub URL, and commit hash.

Do not repackage unrelated themes when the user asks only for README fixes.
