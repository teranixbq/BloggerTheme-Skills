# Working in this repository

This repository holds agent skills for building Blogger themes. It improves by practice: lessons from real themes go back into the skills.

## Rules

- Write everything in English: skills, docs, code comments, commit messages, and pull request text.
- Keep the layout: `skills/` for agent skills, `docs/` for field notes, `examples/` for complete themes, `scripts/` for helpers, `tests/` for validator tests.
- When a theme build teaches something new, update the matching skill or reference in the same change. Do not leave the lesson only in chat or in a commit message.
- When a mistake can be caught mechanically, add a validator check and a test for it.
- Run the validator on every theme file you touch, and run `python3 -m unittest discover -s tests` before committing.
- Never claim a theme works on Blogger until it has been saved on a real blog. Local validation and live verification are different statuses, and the changelog must say which one applies.
- Preserve widget and section ids when editing an existing theme unless the change explicitly accepts losing those widgets.
- Record user-facing changes in `CHANGELOG.md`.
- Commit messages use Conventional Commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, or `chore:`, followed by a short imperative summary in English. Example: `feat: add label and search headings to examples`.
