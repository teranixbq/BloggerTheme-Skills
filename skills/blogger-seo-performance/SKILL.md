---
name: blogger-seo-performance
description: "Make a Blogger theme fast and search friendly with correct meta, schema, headings, images, and ad layout without spam tactics."
---

# Blogger SEO and Performance

Make a Blogger theme fast and easy for search engines to understand. Work on the theme file with the `blogger-theme` skill. This skill covers the head, headings, images, speed, and ad layout decisions inside that file.

## Head and meta

- Keep `<b:include data='blog' name='all-head-content'/>` as the base. It already writes charset, canonical, feed links, favicon, and Open Graph tags. Adding the same tags by hand creates duplicates that fight each other.
- Add only what the include misses for the blog niche, and check the rendered head on a post page and the homepage before adding anything.
- Write meta descriptions through Blogger settings and post search descriptions first. A theme cannot invent a good description for a post that has none.
- Add JSON-LD only when it describes real page content: BlogPosting on posts with the real title, date, author, and image from data tags. Never hardcode fake ratings, fake review counts, or a publisher that does not exist.
- Escape values that go into attributes and JSON. A quote in a post title must not break the markup.

## Headings and structure

- Keep exactly one `h1` per rendered page: blog title on list pages, post title on post pages.
- Use `h2` for card titles and post body sections, `h3` for widget titles. Do not skip levels for visual size, use CSS for size.
- Use semantic landmarks: `header`, `nav`, `main`, `aside`, `footer`, and `article` for posts. Screen readers and search engines both read this structure.
- Give every image a real `alt`. Card thumbnails take the post title. Decorative images take an empty alt.
- Make link text describe the destination. Avoid repeated "read more" links with no post title nearby for context.

## Speed

- Ship plain CSS in the skin. Compile Tailwind, Sass, or similar yourself and paste the result. A CDN framework plus jQuery for a blog layout is weight without benefit.
- Load at most one font family with the weights actually used, and prefer a system font stack when the design allows it. Use `font-display: swap` for web fonts.
- Resize card images with `resizeImage` and add `loading='lazy'` below the first row. Never serve the original multi megabyte upload in a card grid.
- Reserve aspect ratio boxes for images and ad slots so the page does not jump while loading.
- Defer non critical JavaScript to the end of the body, wrap it in CDATA, and guard it so a missing element never throws and blocks the rest.
- Remove Blogger widget CSS with `b:css='false'` only after styling every widget type the sections allow. Unstyled gadgets look broken and owners blame the theme.

## AdSense ready layout

- Reserve named ad sections with fixed minimum height: below header, in the sidebar, and after the post body are the usual slots. Keep ads clear of navigation and download style buttons.
- Never style an ad container to look like site content or a system warning. That risks the AdSense account, not just the theme.
- Leave room for the owner legal pages in the footer menu: About, Contact, Privacy Policy, and Terms when the blog runs ads.
- Do not promise AdSense approval, ranking, or traffic from a theme. A clean theme removes technical obstacles. Approval and ranking depend on content and policy compliance.

## Settings outside the theme

- Point the owner at Blogger settings that matter and that the theme cannot set: search description, custom robots header tags, HTTPS redirect, and the 404 message.
- Warn against blocking `/search` label pages or mobile parameters in a custom robots.txt without understanding the effect. Wrong robots rules hide the whole blog.
- Mention sitemap and Search Console as owner steps after install. The theme alone does not submit anything.

## Verify

- View the rendered head source on homepage and one post. Confirm one canonical, one description, and no duplicated Open Graph tags.
- Run a speed check on the test blog when available, and report the numbers as measured, with the page and date.
- Test with ads and gadgets actually added in Layout, not only the empty shipped sections.
- Report what is proven on a live blog and what is only checked in the file.

## Blogger-specific performance

- Blogger image URLs accept size tokens (`/s1600/`, `/w640-h360/`) and a WebP token (`-rw`). Request the size the slot displays.
- Never lazy-load the hero or featured image; it is usually the LCP element. Lazy-load below-the-fold images, embeds, comments, and ads.
- Reserve space for images and ad slots to prevent layout shift.
- Treat vendor speed claims skeptically: demo scores are usually measured without AdSense. Measure with ads active, on mobile, before claiming a theme is fast.
- Schema makes a page eligible for rich results; it is not a ranking factor by itself and must match visible content.

## Live-audit performance rules (2026-12-30)
- Lazy-load below-fold images, hero/logo eager, decoding async, reserve ad/image space against layout shift.
- Slim ad slots, sticky sidebar ad only, no ads on static pages by default.
- Bundled SVG icons, no icon font/CDN; system sans default, subset web fonts only when identity needs it.
- Numbered pagination and ToC must not break crawlable links; comment links plain text anti-spam.
