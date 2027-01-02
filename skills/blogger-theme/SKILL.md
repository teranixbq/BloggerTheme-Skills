---
name: blogger-theme
description: "Build, convert, edit, and validate Blogger (Blogspot) XML themes with sections, widgets, includables, and data tags that actually install and render."
---

# Blogger Theme

Build Blogger (Blogspot) themes as one XML file. A theme is not an HTML file with a new extension. Blogger parses it as XML, replaces its own tags with blog data, and renders every page type from that single file.

Start from `templates/starter-theme.xml` in this skill folder for a new theme. Read `references/tags.md` for the tag and data cheat sheet. Run `scripts/validate_blogger_theme.py` before delivery.

## Decide the job first

- Ask what the blog is for, who reads it, and which pages matter when the user has not said. Different blog purposes need different list layouts.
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

## Live-audit rules (must apply)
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

## Problems found by comparing themes, and their solutions

- Problem: a theme can pass feature checks while looking unfinished. Solution: review the live result yourself in light and dark mode and judge the style before presenting it; report defects plainly.
- Problem: reusing a previous theme structure makes every new theme feel the same and breaks its dark mode. Solution: ask design and structure questions first, preview desktop and mobile, build a different concept, and flip dark mode through CSS variables without forcing light colors.
- Problem: logo, hero, and dummy images with wrong subject, low resolution, or their own background make the design look broken. Solution: use a transparent wordmark and relevant sharp images; keep hero text concise.
- Problem: grids and article columns leave dead empty space, and very long posts trigger Blogger auto-pagination. Solution: give cards real surfaces, fill or center grid columns, use the container width, and design for the actual posts-per-page count.
- Problem: default sidebar and footer widgets leak empty, glued, or duplicate content. Solution: clean or remove them after install and verify the live page.
- Problem: nested or conditional sections make Restore reject the theme, title-only Header markup drops the logo, and FeaturedPost markup layers image over text. Solution: keep sections as siblings, hide view-only sections with body classes, render `data:image`, and verify featured title and snippet are visibly rendered.
- Problem: editing the wrong blog in a multi-blog account, or claiming mobile works without checking. Solution: verify the selected blog name before editing and verify a real narrow viewport.
- When applying the skills to theme A and theme B produces something strange or different, find the actual problem and its solution first, then record that problem and solution as a general rule. Do not write both themes' symptoms into the global skills.
- Problem: pagination form is assumed instead of chosen. Solution: before building, offer the user the pagination forms and let them choose: previous/next, numbered pages, load more, or infinite scroll for list views, and previous/next post links for single posts. Record the choice and build only that form.
- Problem: comments render glued and duplicated (name touching date, reply/delete touching, repeated reply labels, square avatar) when only the comment container is styled. Solution: style the whole Blogger comment markup as one block and verify with a real comment and reply: round fixed-size avatar floated left, comment block overflow hidden, header flex with gap between name and date, content margin, actions flex with gap, hide the thread toggle label, dedupe repeated reply links keeping exactly one, replies nested with indent and accent line hidden per parent behind a show-replies toggle, comment links stripped to plain text, and the comment form themed in dark mode. Never claim comments work from an empty comment section.
- Problem: comment CSS placed in the skin may not reach the rendered post page, so correct selectors still show glued comments. Solution: verify the comment rules exist in the live post HTML; if the skin drops them, inject the comment stylesheet from the theme script and re-audit the real comment.
- Problem: duplicate horizontal rules appear when a wrapper and the built-in section share the same class and both receive border/margin styling. Solution: inspect the rendered nesting and style only one layer; reset the inner built-in section border, margin, and padding.
- Problem: a prototype that imitates the final result with manual numbers or fake data hides live mechanism defects. Solution: build the prototype with the exact mechanisms the theme will use (CSS counters, same data shapes, same submenu logic) and audit the mechanism, not only the look.
- Problem: structured niche data has no native field, so card meta cannot show without abusing labels or parsing content. Solution: decide at design time which data lives in labels and which lives in content under a heading convention parsed by script with graceful degradation, state the limit, and never promise meta without a data source.
- Problem: ad slots moved by script into the article stay visible on non-post pages, and paragraph-count insertion misses because of editor markup. Solution: hide slots except on the target view and insert relative to structural headings.
- Problem: the active menu is wrong because a home href stored as a full URL prefix-matches every page and a first-parent fallback lights the wrong item. Solution: match by pathname, home only exact, no fallback, derive active state from the post labels.
- Problem: reply comment markup differs from the parent structure, so parent gap and order rules do not apply and DOM reordering glues reply actions. Solution: audit comments with a real reply and check reply action spacing, not only the parent.
- Problem: Layout footer boxes overlap or stay narrow because flex is applied to sections while the flex items are column divs. Solution: template-skin styles the wrapper that is actually the flex item and verifies full width in the editor.
