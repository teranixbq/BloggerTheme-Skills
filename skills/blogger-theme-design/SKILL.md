---
name: blogger-theme-design
description: "Design a Blogger theme with a clear reading flow, responsive layout, dark mode, and accessible typography that fits the blog niche."
---

# Blogger Theme Design

Design the look and reading experience of a Blogger theme. Build the XML with the `blogger-theme` skill and check speed and meta with `blogger_seo_performance`. Run the antislop skills during design work so the result feels crafted for the blog instead of generated from a template.

## Start from the reader flow

- Name the reader task first: scan new posts, read one long article, browse a catalog, or find a tutorial step. Let that task choose the layout before choosing colors.
- Pick one list pattern and commit: text list for writing blogs, cards with thumbnails for visual niches, magazine grid with one featured post for news style blogs, or table like rows for catalogs and downloads.
- Design the post page as carefully as the homepage. Most search visitors land on a post, not the front page.
- Sketch header, list, post, sidebar, and footer at phone width first. Blogger traffic is mostly mobile for most niches.

## Typography and color

- Set body text at 17px or larger with line height around 1.6 and a measure near 65 to 75 characters for articles.
- Use one display choice with character for titles and a quiet stack for body text. Two font families maximum.
- Define colors as Theme Designer variables: background, surface, text, muted text, accent, and border. Check contrast for text and links on both background and card surface.
- Give the theme one signature element tied to the niche, such as a pixel border for a game blog or a ruled notebook margin for study notes. One signature, repeated with restraint, beats decoration everywhere.

## Layout and responsive behavior

- Use CSS grid for cards and flex for the main and sidebar columns. Collapse to one column under about 860px and move the sidebar below the posts.
- Keep tap targets at least 44px tall, including pager links, label chips, and menu items.
- Prevent horizontal scroll from post body content: cap images, tables, code blocks, and embeds at container width, with code scrolling inside its own box.
- Style the gadgets the owner can add, not only the shipped widgets. Generic widget, list, and title styles keep Layout additions from breaking the design.
- Style empty states, the 404 notice, and search with no results. Owners judge a theme by its worst page.

## Dark mode

- Offer dark mode through a body class toggle with the choice stored in localStorage, plus respect for `prefers-color-scheme` on first visit.
- Drive both modes from CSS variables so one variable change flips the whole theme, including cards, widgets, borders, and code blocks.
- Check images, embedded media, and ad slots in dark mode. A white box around every embed reads as a bug.
- Keep the toggle reachable in the header on mobile and label it for screen readers.

## Navigation and discovery

- Put the menu where thumbs reach it on mobile. A simple horizontal scroll row or a disclosure button both work. A hidden menu with no visible affordance does not.
- Show labels as chips or a sidebar list with counts, and link card labels to their label pages.
- Add search in the header or sidebar and design the results list like the homepage list.
- Add related or popular posts only with a real data source, such as the PopularPosts widget or label based links. Do not fake a related posts block with static links.

## Accessibility checks

- Keep visible focus styles on links, buttons, and the menu toggle. Never remove outlines without a replacement.
- Check keyboard order through header, menu, cards, pager, and sidebar.
- Do not convey category or status by color alone. Pair color with text.
- Test at 200 percent zoom and with long Indonesian or English titles, long labels, and posts without images.

## Deliver the design

- Show the design at phone and desktop widths for homepage and post page before calling it done.
- Name the variables the owner can change in Theme Designer and what each one affects.
- State which parts are proven in a rendered preview and which still need a test blog install.

## Feature tiers from the market

- Standard tier users expect: sticky menu with mobile drawer, sticky sidebar, dark mode that remembers the choice, automatic table of contents, related posts, breadcrumbs, share buttons, author box, custom 404, back-to-top.
- Monetisation tier: ad slots above, mid-article, below, in-feed, and sticky sidebar, each editable from Layout with reserved space so ads do not shift layout.
- Differentiators by niche: label-driven post types, landing sections, full-width reading mode, bookmarks, reading time, load-more, article components (download card, pros and cons, spoiler).
- Pick differentiators for the niche instead of shipping everything. Every feature is JavaScript the reader pays for.

## Typography scale and fonts

- Default to the system sans stack. Ship a web font only when the blog identity needs it, from the open licensed packs in the repo `fonts/` folder, with the license kept beside the files.
- Set headline sizes per breakpoint: featured headline about 34px desktop and 22px mobile, post title about 42px and 27px, row title about 20px and 15px. Desktop sizes pasted onto a phone break the layout.
- On mobile, shrink the header with the type: smaller logo, icon-only search button, category row that scrolls sideways, and padding that never lets content touch the screen edge.
- Ship one navigation bar. A main menu plus a second category bar repeating the same labels is clutter, not structure. Categories belong in the menu, the sidebar topic list, or the article labels, not in a duplicate strip under the header.
- Header pattern for game and news blogs, from media references such as GGWP, ONE Esports, IGN, and Eurogamer: one slim bar, logo left, at most six menu items, icon buttons right for search and dark mode, active item marked with an underline. No large search box in the bar. On mobile the menu collapses behind a hamburger into a drawer that holds the search field and the menu list.
- Use one spacing scale (4, 8, 12, 16, 24, 32, 48, 64) for every padding and margin. Nothing touches: header to sub menu, sub menu to content, and card to card each get a visible gap from the scale. Watch shorthand resets such as `padding: 12px 0` erasing container padding.
- Dark mode flips variables, so never use the text color variable as a surface background. A header painted with the ink variable turns white in dark mode. Give fixed dark surfaces their own constant, and screenshot both modes at desktop and mobile widths before delivery.

## Live-audit design rules (2026-12-30)
- Spacing/padding/margin/sizes first, one scale, nothing touches; Layout mirroring the web is built at the start, not patched later.
- Prototype images desktop+mobile, light+dark, realistic dummy content before XML.
- No gradient text/glow/glass defaults; constant colored brand bar allowed; explicit text color every surface; never paint surface with text variable.
- Contextual sub-menu segmented capsule, one active pill, not a copy of header.
- Featured hero merged design, card labels "Menu - Sub Menu", thumbnail bottom aligns with date.
- Social/share fa-style icons on bundled SVG sprite, share icon-only.
- Comments minimalist compact, hierarchy readable, replies hidden per parent.

## Honest visual review before delivery (JelajahNusa audit)

- Before presenting a theme as done, review the live result yourself at desktop width in light and dark mode and judge the style, not only whether features work. Report defects plainly; a working toggle is not a finished design.
- Ask the user design and structure questions before building a new theme, preview desktop and mobile first, and build a genuinely different concept and structure from previous themes. Never recolor-copy a previous theme.
- Dark mode must visibly flip through CSS variables. Never force light colors with `!important` over dark variables, and verify the toggle icon stays visible and changes state in dark mode.
- A logo image with its own background reads as a pasted sticker. Prefer a transparent wordmark at proper masthead size, with a dark-mode variant; keep the masthead height proportional to its content.
- Hero: relevant high-resolution image first or as background, concise text, readable line length, date/category/read-more present. A blurry irrelevant featured image destroys the whole page.
- Dummy images must match the subject and be sharp; wrong stock photos make the design look broken even when layout is correct.
- Cards need a real surface, padding, and spacing; a grid must fill its columns or center fewer cards instead of leaving a dead empty column. Excerpts must not start with dummy disclaimers and must truncate on word boundaries.
- Very long posts trigger Blogger auto-pagination, so the homepage may show far fewer posts than the setting. Warn the user and design the grid for the actual count.
- Article column must use the container width; a narrow column with a huge empty gutter wastes a third of the screen. Style subheadings, author, share, and category on post pages.
- Clean default sidebar widgets after install: empty PopularPosts, glued archive counts, unstyled search buttons, report/profile boxes, and duplicate footer attribution/copyright must be fixed or removed.
- Sections must be siblings, never nested inside a widget includable or wrapped in view conditionals; nested sections make Restore reject the theme. Hide homepage-only or post-only sections with body view classes.
- Header logo rendering needs `data:image` in the Header includable; title-only markup silently drops the uploaded logo. Menu links inside a widget need flex gap on the widget, not only on the nav wrapper.
- FeaturedPost default markup layers image over text; verify title and snippet are visibly rendered, not only present in the page. Image-top text-below is a safe fallback when overlay layering fails.
- Verify the selected blog name before editing in multi-blog accounts, and verify mobile on a real narrow viewport before claiming responsiveness.
