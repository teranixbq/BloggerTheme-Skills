# Theme rules (detailed, from live audit)

## Layout editor (Tata Letak)
- The editor must draw the page: header split left/right full width with a gap, sub-menu full width below with a visible gap, featured full width, main column left, sidebar right beside it flush to the edge, footer split full width.
- Only `b:template-skin` CSS applies in the editor; prefix rules `body#layout`, use `!important` against Blogger's own section/widget styles.
- Sections are siblings; flex wrappers carry column widths (main ~64%, sidebar ~32%). Sidebar widgets stack vertically, never side by side.
- Hide live-only elements (drawer, search bar, action buttons) under `body#layout`; they render in the editor and collapse header height so the sub-menu touches the header. Give the header editor padding-bottom.
- Section `min-height` must contain the inner widget card; otherwise the card protrudes below the section border.
- Section ids are camelCase (hyphens warn). Every visible area is a Layout section/widget; nothing owner-facing is hardcoded.

## Widgets (each documented: function, input, example, behavior)
- Header: blog title or logo image (placement: image instead of title/description). Theme constrains logo height/max-width.
- Menu Utama (LinkList): one widget for menu + sub-menu, items `Parent > Child`, e.g. `Honor Of Kings > Hero`. Parent underline and contextual sub-menu derive from URL; unique labels per section so URLs carry context; never session-memory workarounds.
- Artikel Pilihan (FeaturedPost): owner picks the post; use Blogger default markup; selection is lost on Restore and must be re-picked; hero = accent border, badge, snippet, CTA aligned with image bottom, flush full-height image, gradient blend, hi-res size segment rewrite.
- Paling Dibaca (PopularPosts): numbered rank + title only, links via `data:post.url`.
- Topik (Label): name + count, counts not glued to names.
- Iklan Top/Mid/Last/Sidebar (HTML): owner pastes ad code; slim reserved height; sidebar ad sticky.
- Teks Footer (Text), Menu Footer (LinkList), Media Sosial Footer (LinkList, name maps to fa-* icon on bundled SVG sprite), Credit Tema (Text, visible credit link).

## Pages
- Static page default: no comments, no Top/Mid/Last ads. Sidebar optional per page need; removing the sidebar removes its ads. Default, not absolute.

## Pagination
- Default Previous/Next. Numbered 1 2 3 4 5 … 10 supported. Homepage may use Load More or Next.
- Numbered links: `/search?updated-max=<last published on previous page>&max-results=N`; Blogger ignores `page=`.
- Post pages: Previous/Next cards with article titles.

## Table of contents
- Automatic from H2/H3 on post pages; after first image if present, else after title; numbered H2, bullet H3, minimize toggle; not on static pages.

## Comments
- Minimalist compact rows; replies hidden per parent ("Lihat N balasan"), expanded nested with left accent line; one Balas action; reply tag chip; comment-body links become plain text (anti-spam innerlink); no duplicate "Posting Komentar" card; dark-mode input.

## Ads and media
- Homepage Top + Sidebar only; post Top/Mid inside/Last before comments; static page none by default. Lazy-load below-fold images, hero/logo eager, decoding async. Lightbox single popup, suppress Blogger's via capture + stopPropagation.

## Spacing and design
- Spacing/padding/margin/sizes first: one scale (8/16/24/32/48), nothing touches, shorthand resets checked, explicit text color on every surface, both light/dark designed, constant colored brand bar allowed, no gradient text/glow/glass defaults, system sans default, bundled SVG icons with state animation, share icon-only.

## Comments in detail
- Hierarchy must be readable at a glance: original comment vs reply. Replies hidden per parent behind "Lihat N balasan"; expanding shows replies nested inward with a left accent line marking they belong to that parent. Never hide all comments behind one toggle.
- Minimalist and space-saving: no big empty cards, thin separators, small round avatars (32px, object-fit cover, never ovals), name and date on one line with a gap (never glued), font about 14.5-15px.
- Blogger markup traps: flex on `.comment` turns the replies list into a side column (use block); duplicate "Balasan/Balas" labels must be deduplicated without hiding `.comment-reply` (that removes the reply action); one-level threading means replies have no Balas of their own.
- Clicking Balas shows a "Membalas @name" tag chip near the form; the form is an iframe, so the tag cannot be typed into the input automatically.
- Security: links inside comment bodies automatically become plain text so nobody can spam innerlinks, including comments loaded later (MutationObserver).
- Remove duplicate chrome: the "Posting Komentar" heading/card and the empty form card border/padding; keep only the compact "Masukkan Komentar" input. Dark mode: comment input dark too.
- Static pages: no comments by default.
