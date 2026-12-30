# Contributing

Thanks for helping these skills get better. The most valuable contributions come from real Blogger themes: something Blogger rejected, a widget that behaved unexpectedly, or a design choice that failed on a live blog.

## Before you start

- Read `AGENTS.md` for the repository rules.
- Keep everything in English.

## Making a change

1. Put the lesson where the next builder will find it: the matching file under `skills/`, a reference, or a note under `docs/`.
2. If the mistake can be caught mechanically, add a check to `skills/blogger-theme/scripts/validate_blogger_theme.py` and a test under `tests/`.
3. Validate every theme file you touched:

   ```bash
   python3 skills/blogger-theme/scripts/validate_blogger_theme.py path/to/theme.xml
   python3 -m unittest discover -s tests
   ```

4. Add a line to `CHANGELOG.md` saying what changed and how it was verified. Say plainly when a theme has not been tested on a live blog yet.

## Pull requests

- One topic per pull request.
- Explain the Blogger behavior behind the change, not only the edit itself.
- Link the theme or blog where the lesson was learned when you can share it.

## Commit messages

Use Conventional Commits so history stays standardized: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, or `chore:`, followed by a short imperative summary in English.
