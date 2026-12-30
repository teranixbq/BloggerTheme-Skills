# Template Landscape: What Real Blogger Themes Teach Us

Notes from analysing widely used Blogger themes (Indonesian magazine themes such as LinkMagz and VioMagz, international themes such as Seoify, news and niche themes) and current platform documentation. Patterns only: no third-party code is copied into this repository, and premium themes must never be redistributed or cloned.

## What users actually buy

Monetisation and convenience, not decoration. The features present in almost every successful theme:

- Sticky header menu with a mobile drawer, sticky sidebar, multi-column footer.
- Dark mode toggle that remembers the reader choice and respects the system preference first.
- Automatic table of contents built from article headings.
- Related posts below the article, sometimes also mid-article ("read also").
- Breadcrumbs, share buttons, author box, back-to-top, custom 404.
- Ready-made ad slots: above the article, one or two mid-article, below the article, in-feed on the homepage, sticky sidebar, matched content. In the analysed themes these are separate Layout sections with HTML widgets, so the owner pastes ad code without opening Edit HTML.
- Settings through the Layout editor: a "template settings" HTML widget, menu widget, social icons widget, custom CSS and custom JavaScript widgets. This is the single most important architecture lesson. Configuration stored in widgets survives a theme update; configuration edited into the XML does not.
- Theme Designer variables for colors, fonts, and width. Mature themes declare dozens (48 to 79 in the analysed set).
- Lazy loading for below-the-fold images, YouTube embeds, comments, and ads, plus thumbnails requested at the size actually displayed.

## Patterns worth reusing

- **Label as post type.** A label such as "Product" or "Advertorial" switches how a post renders (order buttons, hidden author). Powerful, but document the lock-in: those posts lose their special rendering under another theme.
- **Feed-driven widgets.** Related posts, trending, per-label blocks, and load-more are usually built on the blog feed (`/feeds/posts/default/...?alt=json-in-script`). They require the site feed to be set to Full, and they fail quietly when a label has one post or thumbnails are external. Always ship a fallback and document the feed requirement.
- **Shortcodes in post HTML** turned into components by theme JavaScript. Strong, but content lock-in: the markup shows raw under another theme. Prefer components that degrade to readable HTML.
- **Many small sections.** The analysed magazine themes use 21 to 25 sections. Granular sections are what make the Layout editor feel like a page builder.

## What to avoid

- **AMP.** Blogger never supported AMP officially; "AMP Blogger themes" are workarounds, and Google no longer requires AMP for Top Stories. Build for Core Web Vitals instead.
- **Encrypted JavaScript and locked credit links.** Users cannot audit what the script does, and cracked copies are a known malware and spam-backlink vector.
- **jQuery and icon fonts** where a few lines of vanilla JS and inline SVG do the job. The heaviest analysed themes carried 130 KB or more of script and over 200 KB of CSS in a single file.
- **Duplicate meta and schema.** `all-head-content` already emits canonical, feed links, and Open Graph. Schema must describe what is visible on the page; it makes a page eligible for rich results, it does not raise rankings by itself.
- **Marketing claims as specs.** "Loads in under a second" and "PageSpeed 99" are usually measured on demos without AdSense. Measure with ads active, on mobile, and say so.

## Performance specifics

- Blogger image URLs accept size tokens (`/s1600/`, `/w640-h360/`) and a WebP token (`-rw`). Request the size the slot displays; never ship a 1600px image into a 300px card.
- Do not lazy-load the hero or featured image: it is usually the LCP element. Reserve space for images and ad slots to prevent layout shift.
- One webfont family with `display=swap`, or system fonts. Every extra weight is a request.

## Delivery rules learned from user complaints

Every theme produced with these skills ships with:

1. Backup instructions before installation.
2. A plain list of what is lost on update or theme change (widgets, XML edits, colors), and what survives (posts, comments, pages, widget-stored settings).
3. Honest verification status: local validator pass is not the same as saved and rendered on a live blog.
4. Feed requirements stated up front when a feature depends on the feed.
