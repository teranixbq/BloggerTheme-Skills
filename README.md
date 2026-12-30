# BloggerTheme-Skills

Agent skills and field notes for building Blogger (Blogspot) themes that actually install, render on every page type, and stay editable from the Blogger Layout editor.

This repository grows with practice. Every theme built with these skills should feed lessons back into the skills, the references, or the validator, so the next theme starts smarter than the last one.

## Skills

| Skill | What it covers |
| --- | --- |
| [`blogger-theme`](skills/blogger-theme/SKILL.md) | The core craft: theme XML anatomy, sections, widgets, includables, data tags, page types, converting HTML designs, and validating before delivery. Ships a starter theme, a tag cheat sheet, and a validator script. |
| [`blogger-theme-design`](skills/blogger-theme-design/SKILL.md) | Reading flow, list patterns, typography, responsive layout, dark mode, navigation, and accessibility checks. |
| [`blogger-seo-performance`](skills/blogger-seo-performance/SKILL.md) | Head and meta discipline, headings, image sizing, speed, and AdSense-ready ad layout without spam tactics. |

## Install

Copy the skill folders into your agent skills directory. For example, for a project-local setup:

```bash
git clone https://github.com/teranixbq/BloggerTheme-Skills.git
cd BloggerTheme-Skills
./scripts/install-skills.sh .agents/skills
```

The script copies all three skills into the target folder you pass. Adjust that folder to your agent. Each skill is a plain `SKILL.md` with frontmatter, so any agent that reads skill folders can use them.

## Validate a theme

```bash
python3 skills/blogger-theme/scripts/validate_blogger_theme.py path/to/theme.xml
```

The validator checks XML well-formedness plus the Blogger rules that most often make Edit HTML refuse a theme: namespaces, exactly one `b:skin`, unique section and widget ids, a Blog widget, sections containing only widgets, and HTML entities that XML does not know.

Run the validator tests with `python3 -m unittest discover -s tests`. Continuous integration runs the same checks on every push.

A passing validator means the file structure is sound. It does not prove Blogger accepts the theme. Always test on a throwaway blog before a live one, and back up the current theme first.

## Repository layout

```text
skills/      Agent skills, one folder per skill
docs/        Field notes the skills are built on
examples/    Complete themes built with the skills
scripts/     Install helper
tests/       Validator tests
```

## Examples

Four original example themes, one per archetype. Each passes the validator; none is verified on a live Blogger blog yet.

- [`examples/magazine`](examples/magazine/README.md) — news and magazine: sticky menu, post grid with lead story, sticky sidebar, ad slots, automatic table of contents, related posts.
- [`examples/minimal`](examples/minimal/README.md) — minimal editorial: one serif reading column, no sidebar, no ad slots.
- [`examples/recipe`](examples/recipe/README.md) — recipe niche: warm cards, category labels, print button, ingredient styling.
- [`examples/pixel-lab`](examples/pixel-lab/README.md) — asset blog (pixel art, Roblox assets, Blender, tutorials) with a pixel 3D look.

## Field notes

The original research notes live in [`docs/`](docs/):

1. [Styling Architecture](docs/01-styling-architecture.md) — pure CSS versus Tailwind inside Blogger.
2. [Blogger XML Structure](docs/02-blogger-xml-structure.md) — the shape of a theme file.
3. [Sections, Widgets, Components](docs/03-sections-widgets-components.md) — layout building blocks.
4. [Data Tags and Conditions](docs/04-data-tags-conditions.md) — reading blog data and branching on page type.
5. [Template Generation Guidelines](docs/05-template-generation-guidelines.md) — rules for generating templates.
6. [Credit Protection](docs/06-credit-protection-obfuscation.md) — protecting a credit link, and its limits.
7. [Template Landscape](docs/07-template-landscape.md) — what real Blogger themes teach us: feature tiers, settings-widget architecture, feed-driven widgets, and what to avoid.
8. [Frontend Integration](docs/08-frontend-integration.md) — CSS architecture, vanilla JavaScript versus jQuery, bundled open source SVG icons, and minification inside one XML file.
9. [Typography and Fonts](docs/09-typography-and-fonts.md) — system sans by default, optional open licensed font packs in `fonts/`, and a desktop and mobile type scale.
10. [Spacing and Layout](docs/10-spacing-and-layout.md) — one spacing scale for padding and margin, and the bugs that make a theme look off.
11. [Design Rules](docs/11-design-rules.md) — checks learned by building a real game blog theme with owner screenshot review: prototype first, realistic dummy content, navigation, spacing, typography, light and dark mode, icons.
12. [Layout and Content System](docs/12-layout-content-system.md) — widgets versus posts, smart fallback demo content, label driven homepage sections, and the new blog setup order, from the FlowMinima build.
13. [Live Blog Findings](docs/13-live-blog-findings.md) — defects only visible on a real blog: Restore refusal, default widget markup leaks, comments, footer credit, image lightbox, design fidelity.

## How this repo evolves

- Build a theme with the skills.
- When Blogger rejects something, a widget behaves unexpectedly, or a design choice fails on a real blog, write the lesson into the matching skill or reference in the same change.
- Add a validator check whenever a mistake can be caught mechanically.
- Record the change in [CHANGELOG.md](CHANGELOG.md) with what was verified and what is still untested on a live blog.
- Keep everything in English: skills, docs, code comments, commit messages, and pull request text.

## Status

- Starter theme and all four examples pass the local validator.
- None has been verified by saving it on a live Blogger blog yet. That test is the next milestone.
