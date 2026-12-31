---
name: blogger-theme
description: "Build, convert, edit, and validate Blogger (Blogspot) XML themes with sections, widgets, includables, and data tags that actually install and render."
---

# Blogger Theme

Build Blogger (Blogspot) themes as one XML file. A theme is not an HTML file with a new extension. Blogger parses it as XML, replaces its own tags with blog data, and renders every page type from that single file.

Start from `templates/starter-theme.xml` in this skill folder for a new theme. Read `references/tags.md` for the tag and data cheat sheet. Run `scripts/validate_blogger_theme.py` before delivery.

## Decide the job first

- Ask what the blog is for, who reads it, and which pages matter when the user has not said. A magazine, a portfolio, a tutorial blog, and a shop catalog need different list layouts.
- Separate three jobs and name which one you are doing: build from scratch, convert an HTML design, or edit an existing theme.
- When editing an existing theme, keep every section id and widget id unchanged unless the user accepts losing that widget and its settings. Renaming `Blog1`, `Header1`, or a sidebar widget id deletes the old widget on save.
- Back up before replacing a live theme. Tell the user to download the current theme first (Theme, then the dropdown, then Backup), and test on a throwaway blog when the change is large.

## Anatomy of a theme

- Start with the XML declaration and doctype, then one `<html>` root holding one `<head>` and one `<body>`.
- Put the four namespaces on the root: the XHTML default plus `xmlns:b`, `xmlns:data`, and `xmlns:expr`. Without them the Blogger tags are invalid XML.
- Use the current generation attributes on the root: `b:layoutsVersion='3'`, `b:defaultwidgetversion='2'`, and `b:responsive='true'`.
- Set `b:css='false'` only when the theme styles every widget itself. Leave Blogger widget CSS on when the theme relies on built in widget markup you did not style.
- Add `expr:lang='data:blog.locale'` and `expr:dir='data:blog.languageDirection'` so language and text direction follow the blog settings.
- Write valid XML everywhere: close every tag, quote every attribute, escape `&` as `&amp;`, and use numeric entities such as `&#169;` instead of HTML entities such as `&copy;`.
- Put JavaScript inside CDATA or escape `<` in comparisons. A raw `<` in a script or a condition breaks the save.

## Head and skin

- Put the viewport meta, `<title><data:view.title.escaped/></title>`, and `<b:include data='blog' name='all-head-content'/>` in the head. The include writes charset, canonical, feeds, favicon, and Open Graph tags, so do not duplicate them by hand.
- Put all CSS in exactly one `<b:skin>` inside CDATA. A second skin or CSS outside it will not survive the way you expect.
- Declare Theme Designer variables at the top of the skin inside a CSS comment, with double quoted attributes, then use them as `$(variable.name)` in the CSS. Single quoted variable attributes are refused.
- Expose the choices an owner actually changes: text color, background, accent, link color, page width, and base font. Do not expose fifty variables nobody touches.
- Add a `<b:template-skin>` with `body#layout` rules so the Layout editor boxes roughly match the real page. A broken layout editor makes owners afraid to touch widgets.

## Sections and widgets

- Build the body from sections. A section is an area such as header, main, sidebar, or footer, and it may contain only widgets. Split a section in two when you need plain HTML between widgets.
- Give each section a unique id with letters and numbers, a readable `name` for the Layout editor, and `showaddelement` set on purpose: `no` for fixed areas, `yes` where the owner may add gadgets.
- Give each widget a unique id in the form type plus number, such as `Header1`, `Blog1`, `Label1`, `LinkList1`. Set `locked='true'` only for widgets that must never move, above all the Blog widget.
- Mark the main gadget area with `preferred='yes'` so widgets the owner adds land in the sidebar instead of a random section.
- Remember that sections and widgets render as divs carrying their ids, so CSS can target `#sidebar .widget` and similar selectors.
- Style the built in widget markup you allow. If the sidebar accepts any gadget, style `.widget`, `.widget-title`, and list widgets generically instead of only the one widget you shipped.

## Includables, loops, and data

- Give every widget you customize a `main` includable. Split repeated markup into named includables and call them with `<b:include name='postCard' data='post'/>`, declaring `var='post'` on the includable that receives it.
- Loop posts with `<b:loop values='data:posts' var='post'>` inside the Blog widget. Outside that widget, `data:posts` is not in scope.
- Print values with data tags such as `<data:post.title/>` and compute attributes with `expr:` such as `expr:href='data:post.url'`. Never write `href='data:post.url'` as a plain attribute.
- Branch on page type with `data:view` flags: `isHomepage`, `isMultipleItems`, `isSingleItem`, `isPost`, `isPage`, `isLabelSearch`, `isSearch`, `isArchive`, and `isError`. Prefer these over the older `data:blog.pageType` in new themes.
- Handle every page type in the Blog widget: error page, list pages with cards and pager, and single post or page in full. A theme that only looks right on the homepage is not finished.
- Show an empty state when `data:posts.empty` is true, and label and search headings when those views are active.
- Use `resizeImage(data:post.featuredImage, 640, "16:9")` for card thumbnails instead of loading the original upload. Guard it with a check that the featured image exists.
- Keep one `h1` per page. On list pages the blog title is the `h1`. On a post page the post title is the `h1` and the blog title drops to a paragraph.

## Converting an HTML design

- Map each HTML area to a section before writing code: header, navigation, main, sidebar, footer, and any ad or promo slot.
- Replace static post cards with the Blog widget loop, static titles with data tags, and static menus with a LinkList widget or a Pages widget the owner can edit in Layout.
- Move CSS into the skin and remove build steps the owner cannot run. Compile Tailwind or Sass yourself and ship plain CSS in the XML. Never require a server or a CDN framework for basic layout.
- Rewrite asset paths. Blogger has no local folder, so images and fonts must be hosted URLs, uploaded through Blogger, or inline SVG and data URIs kept small.
- Convert every void element to XML form: `<br/>`, `<hr/>`, `<img .../>`, `<meta .../>`, `<link .../>`, and `<input .../>`.

## Comments, pager, and extras

- Keep the pager inside the Blog widget using `data:newerPageUrl` and `data:olderPageUrl`, guarded so empty links never render.
- Decide comments on purpose: Blogger comments, embedded comments, or none. When you customize the Blog widget main includable, check that comments still render on post pages, because replacing main can silently drop them.
- Add search as a form pointing at the blog search path or as a BlogSearch widget, and test the search results view, not only the form.
- Put ad slots in their own sections with reserved height so ads do not shift the layout, and never place ads so they cover navigation or mimic download buttons.

## Validate and deliver

- Run the validator: `python3 skills/blogger-theme/scripts/validate_blogger_theme.py theme.xml`
- Fix every error it reports. Treat warnings as decisions to explain, not noise to ignore.
- Preview the rendered result before claiming it works. Render a local HTML mock from the same CSS when no test blog is available, and say plainly that Blogger itself has not accepted the file yet.
- Check these views at phone and desktop widths: homepage, one post, one static page, label page, search with no results, archive, and 404.
- Deliver the XML file plus install steps: back up, Theme, Customize dropdown, Edit HTML, replace all, save, then check Layout and each page type.
- State what changed, what was verified, and what still needs the user test blog. "File created", "ready to test", and "proven on Blogger" are three different statuses.

## Architecture lessons from real themes

- Store owner configuration in Layout widgets (settings, menu, social icons, custom CSS/JS, ad code), never only in XML edits. Widget content survives theme updates; XML edits do not.
- Use many small sections. Granular sections are what make the Layout editor feel like a page builder, and each ad slot deserves its own section.
- Feed-driven features (related posts, trending, per-label blocks, load-more) require the site feed set to Full. Document that requirement, and give every feed feature a quiet fallback for single-post labels and missing thumbnails.
- Labels can act as post types (product, advertorial), and shortcodes can become components, but both lock content to the theme. Prefer markup that degrades to readable HTML, and document the lock-in.
- Do not build AMP variants. Blogger never supported AMP officially; build for Core Web Vitals.
- Never ship encrypted JavaScript or locked credit links. The owner must be able to audit every script in the theme.
- Delivery includes backup instructions, a list of what an update removes and what survives, and an honest verification status.

## Frontend layers inside the XML

- Build the design as plain HTML and CSS first, review desktop and mobile screenshots, then convert to sections and widgets.
- Default to vanilla JavaScript in one CDATA block at the end of the body. Use jQuery only when a real component needs it, pinned and deferred, with the reason written down.
- Bundle open source icons as an inline SVG sprite with only the icons used. No icon font and no CDN. Keep the license note in the theme comment.
- Prefer solid colors with a written reason over gradient text, glow, and glass everywhere. Minify the shipped CSS and JavaScript and measure the final file size.
- Plan content entry before building: Layout widgets for static text and images, posts with labels for growing collections. Ship smart fallback demo content so an unfilled widget or empty label section still looks intentional, and document the setup order and label names for the owner.
- A Blogger theme is a blog template first, never a landing page with a blog attached. Required core: Blog widget post loop, single post page with comments, label, search, and archive views, static pages, pager, and 404. Homepage hero and collection sections are additions around that core.
- Customize PopularPosts, Label, and Archive includables; default markup leaks snippets and glued counts into the sidebar. Style the full comments block and test with a real comment. Footer with brand, menu, copyright, and visible credit is part of the base build. Post images open in a lightbox with a close button, never redirect to the raw image URL.

## Live-audit rules (must apply, learned 2026-12-30)
- Layout editor must draw the page: header split full width with gap, sub-menu full width with gap, featured full width, main left, sidebar right flush, footer split. Only `b:template-skin` applies there; `body#layout` + `!important`; sections siblings; sidebar widgets vertical; hide drawer/search/actions in editor or header collapses; section min-height contains inner widget card.
- Every visible area editable in Layout, no hardcoded owner content. Menu+sub-menu one LinkList `Parent > Child`; unique labels per section, never session workarounds.
- FeaturedPost default markup only; selection lost on Restore; hero accent border/badge/CTA aligned/flush image/gradient blend/hi-res size segment.
- PopularPosts `data:post.url`. Header logo height-constrained.
- Static page default: no comments, no Top/Mid/Last ads, sidebar optional.
- Pagination default Previous/Next; numbered supported via `/search?updated-max=...&max-results=N`; homepage may Load More.
- Automatic ToC on posts after first image else after title; numbered H2, bullet H3, minimize.
- Comments: replies hidden per parent, nested accent line, minimalist, anti-spam plain-text links, no duplicate Post a Comment card.
- Ads Layout HTML widgets Top/Mid/Last/Sidebar sticky; homepage Top+Sidebar; lazy-load below fold; single lightbox via capture stopPropagation.
- Full detail: docs/14-theme-rules.md and docs/13-live-blog-findings.md. Read them before building.
- Install path: Restore can refuse a valid theme generically; Edit HTML paste is the proven fallback. Never claim Blogger proof until saved and rendered on a real blog; audit homepage, post, label, static page, Layout editor, comments with a real reply.
- Footer and visible credit are base build, not extras. Credit protection/obfuscation remains an owner decision (docs/06); do not implement locked credit or encrypted JS without it.
- Validator must pass with 0 warnings; mechanically catchable mistakes become validator checks plus tests.
- Accumulated append-only CSS/JS overrides silently break fixes: grep duplicate selectors/handlers before editing; verify appended CSS is inside the skin CDATA.

## Global theme delivery rules

- Before presenting a theme as done, review the live result yourself at desktop width in light and dark mode and judge the style, not only whether features work. Report defects plainly.
- Ask the user design and structure questions before building a new theme, preview desktop and mobile first, and build a genuinely different concept and structure from previous themes. Never recolor-copy a previous theme.
- Dark mode must visibly flip through CSS variables. Never force light colors with `!important` over dark variables, and verify the toggle icon stays visible and changes state in dark mode.
- A logo image with its own background reads as a pasted sticker. Prefer a transparent wordmark at proper size, with a dark-mode variant; keep header height proportional to its content.
- Hero and dummy images must be relevant and sharp; a blurry irrelevant featured image destroys the whole page. Keep hero text concise with readable line length.
- Cards need a real surface, padding, and spacing; a grid must fill its columns or center fewer cards. Excerpts must not start with dummy disclaimers and must truncate on word boundaries.
- Very long posts trigger Blogger auto-pagination, so the homepage may show far fewer posts than the setting. Warn the user and design the grid for the actual count.
- Article column must use the container width without a huge empty gutter. Clean default sidebar and footer widgets after install: empty popular posts, glued archive counts, unstyled search, report/profile boxes, duplicate attribution/copyright.
- Sections must be siblings, never nested inside a widget includable or wrapped in view conditionals; nested sections make Restore reject the theme. Hide view-only sections with body view classes.
- Header logo rendering needs `data:image` in the Header includable. Menu links inside a widget need flex gap on the widget, not only on the nav wrapper.
- FeaturedPost default markup layers image over text; verify title and snippet are visibly rendered, not only present in the page.
- Verify the selected blog name before editing in multi-blog accounts, and verify mobile on a real narrow viewport before claiming responsiveness.
- When applying the skills to theme A and theme B produces something strange or different, find what actually differs between the two themes first, then clarify that difference in the skills as a general rule. Do not record a one-theme symptom as a design-specific rule.
