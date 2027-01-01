# Changelog

## Unreleased

- Added desktop web screenshot example for the travel magazine theme.

- 2026-12-30: Live-audit rules recorded in the skills from live theme testing.

- Added live blog findings and redesigned the game theme to match the approved prototype: custom PopularPosts and Label includables, styled comments, footer with credit, image lightbox.

- Verified on a live Blogger test blog (sgeemu-dummy-test.blogspot.com, 2026-12-30): theme saved via Edit HTML after Restore upload was refused, homepage, long post with table and comments, label page, and pager all render. Restore upload refusal is a known install path limit to document.

- Clarified scope: themes are real blog templates with post loop, post page, comments, label, search, archive, static pages, pager, and 404. Validator now warns when comments, pager links, or label and search view handling are missing.

- Added layout and content system notes from the FlowMinima build session: widgets versus posts, smart fallback, label driven sections, setup order, locked widget and image wrapper gotchas. Multiple Blog widgets per template remains unverified on a real blog.

- Added design rules learned from the SGeemu game theme prototype: screenshot-first process, realistic dummy content, single navbar with contextual sub menu, segmented sub menu control, spacing scale, mobile type scale, designed light and dark modes with a constant brand bar, bundled SVG icons with state animation. Prototype only, not yet verified on a live Blogger blog.

- Added frontend integration notes, typography and font guidance, and open licensed font packs (Plus Jakarta Sans and Inter, Latin subset woff2 with licenses). Default remains the system sans stack. Not yet verified on a live Blogger blog.

- Added three example themes (magazine, minimal, recipe) and a template landscape analysis in `docs/07-template-landscape.md`, based on patterns from widely used Blogger themes. No third-party code is included.
- Restructured the repository: kebab-case doc names, `AGENTS.md`, `CONTRIBUTING.md`, an install script, validator tests, and CI validation.

- Added three agent skills: `blogger-theme`, `blogger-theme-design`, and `blogger-seo-performance`.
- Added a starter theme, a tag and data cheat sheet, and a theme validator script.
- Added the Pixel Lab example theme.
- Moved the original field notes into `docs/` without changing their content.
- Verified locally: starter theme and Pixel Lab pass the validator, and the validator rejects malformed XML.
- Not yet verified: saving either theme on a live Blogger blog.
