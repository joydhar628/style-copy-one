# Contributing

Thanks for helping improve Style Copy One.

## Guidelines
- Keep the workflow tool-agnostic unless adding an optional integration.
- Never claim a source was inspected when it was inaccessible.
- Mark estimates and uncertainty explicitly.
- Prefer reusable, brand-editable settings over creator-specific copying.
- Do not add copyrighted footage, logos, music, or proprietary assets without permission.
- Keep `SKILL.md` focused; place detailed reference material in `references/`.
- Add or update tests when changing workflow behavior.

## Suggested workflow
1. Open an issue describing the use case or bug.
2. Make a focused change.
3. Validate with `python scripts/validate_skill.py`.
4. Include before/after examples where practical.
5. Submit a pull request with a concise explanation.

## Useful test cases
Accessible URLs, blocked/private URLs, uploaded video, screenshots-only input, and brand-palette replacement.
