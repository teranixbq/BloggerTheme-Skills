# Live Blog Findings

From installing the game theme on a real test blog with fifteen posts, 2026-12-30. Local validation passed; these defects only appeared live.

## Install path

- Theme Restore upload can refuse a valid theme with a generic message. Edit HTML paste and save is the proven install path. Document both, and never call a theme broken from the Restore refusal alone.

## Default widget markup leaks

- Built in widgets render their own markup. PopularPosts ships full snippets and thumbnails, so the sidebar becomes a second article list. Customize its includable: rank number, title, label only.
- Label and Archive widgets print counts glued to names. Style or customize them; check the rendered text, not the widget name.
- Blogger default styles can uppercase titles and add letter spacing. Reset `text-transform` and `letter-spacing` explicitly on headings and widget titles.
- Author data may be empty in list meta depending on blog settings. Do not design meta that breaks when author is missing.

## Comments

- The comment section inherits Blogger markup: avatar, author, timestamp, actions, reply form. Unstyled it reads as broken layout, with actions glued together. Style the whole block: spacing, avatar shape, action gaps, form surface in both modes. Test by posting a real comment.

## Footer and credit

- Footer and credit are part of the base build, not an afterthought: brand, short description, menu links, copyright year, and a visible theme credit link. A footer containing one placeholder sentence fails review.

## Images

- Clicking a post image must open a lightbox popup with a close button, not redirect to the raw image URL. Intercept image links in the post body, show the large image in an overlay, close on button, backdrop, and Escape.
- Card thumbnails use the featured image cropped to the card ratio. The featured story image sits flush with its card.

## Design fidelity

- Compare the live blog against the approved prototype screenshot side by side. Header, sub menu, featured card, list rows, and sidebar must match the prototype structure. A theme that merely works but looks like a different site fails.

## Second live review

- No card inside a card. The post article is one surface; inner Blogger wrappers get no border, padding, or background of their own.
- The comment form is a Blogger iframe that stays white in dark mode. Invert it in dark mode so the input matches the theme, and verify visually.
- Sidebar spacing belongs to the section flex column, because each widget renders inside its own wrapper div. Gap on the aside alone leaves boxes touching.
- The sidebar must survive Layout customization: owner removes Archive, Topics, or PopularPosts, adds another gadget, or reorders them. Test each condition; every widget carries its own box styling and spacing.
- Footer stays simple: brand, one line, a few links, copyright, credit. No multi column sitemap unless the blog needs it.

## No hardcoded owner content

- Menu, sub menu, footer text, footer links, credit, logo, and sidebar widget titles come from Layout widgets (Header, LinkList, Text, widget title settings), never hardcoded in XML. The owner edits them in Layout without touching code.
- JavaScript only adds state, such as the active menu item from the current URL. It never contains the menu items themselves.
- Ship sensible default widget content where Blogger allows it, and document which Layout widget controls each visible area.

## Everything visible is editable in Layout

- Menu, sub menu, featured post, sidebar widgets, footer text, footer menu, footer social media, and credit are all Layout widgets. Nothing the owner might change lives only in XML.
- Featured post uses the FeaturedPost widget so the owner picks the article in Layout; removing it collapses the slot with no empty gap.
- Social media is a LinkList widget in the footer; owner adds, removes, or reorders networks without code.
- Sidebar is optional per widget: owner may run zero, one, or many sidebar gadgets. Test each count.
- Arrange sections so Blogger Layout mirrors the page: header, menu, sub menu, featured, main, sidebar, footer areas in visual order, each section named by its job. A Layout screen that does not match the page fails review.

## Layout screen must draw the page

- Blogger Layout renders sections using the widths and floats declared for section ids in the skin. Declare geometry for every section so the Layout screen mirrors the page: logo left and menu right on top, sub menu full width under them, featured full width, main content left with sidebar on the right, footer areas at the bottom.
- Name section ids by position and job (headerLogo, headerMenu, subMenu, featuredPost, mainContent, sidebarRight, footerText, footerMenu, footerSocial, footerCredit) because the id is the label the owner sees in Layout.
- Verify by opening Layout after install and comparing it with the live page shape. Overlapping or stacked sections that do not match the page fail review.

- Section geometry only mirrors the page when sections are siblings. A section wrapped in its own div or aside takes the wrapper width in Layout and stacks full width, however the skin declares it. Keep main and sidebar sections as siblings and lay the page out with the same floats the Layout screen reads.
- Verify every section actually exists in the file before install; a silent failed insertion ships a missing featured slot.

## Defaults learned from the SGeemu live audit (2026-12-30)

### Static pages
Default: a static page (ordinary page, `/p/...`) has no comments and no Top/Mid/Last ads. The sidebar is optional on pages: keep it only when the page needs it; when the sidebar is removed on a page, its ads go with it. This is a default, not a hard rule — sometimes the sidebar is deliberately removed on pages, sometimes kept.

### Pagination
Default pagination is Previous / Next. Numbered pagination (1 2 3 4 5 … 10) is the other supported pattern. On the homepage, Load More or Next pagination are also acceptable. Verified live: Blogger ignores `page=`; numbered links need `/search?updated-max=<published of last entry on previous page>&max-results=N` (the `/` path with updated-max returned the same posts). Post pages use Previous/Next with article titles.

### Table of contents
Default: post pages get an automatic table of contents from H2/H3 headings. Position: after the first image when the post has one, after the title when it does not. Numbered H2 entries, indented bullet H3 entries, minimize toggle. Hide on static pages.

### Layout editor geometry
Only `b:template-skin` CSS applies in the editor; Blogger's own section/widget styles need `!important`. Sections must be siblings for side-by-side geometry; flex wrappers with explicit widths make the sidebar vertical and flush right, footer split full width, header logo/menu split 48/48 with a gap. Hidden live elements (drawer, search bar, actions) still render in the editor and collapse header height — hide them under `body#layout` and give the header editor padding, or the sub-menu touches the header. Section `min-height` must contain the inner widget card or it protrudes below the section border. Slight right-edge overflow outside the gray base persisted; proportions and order were correct.

### Widgets, menu, labels
Menu and sub-menu live in one LinkList widget, items named `Parent > Child`; the theme splits them. Never work around ambiguous navigation with session memory: give each section unique labels (e.g. Honor Of Kings Hero vs Arena Of Valor Hero) so the URL carries context. Card label lines read "Menu - Sub Menu", shortened and deduplicated. PopularPosts links use `data:post.url` (`data:post.href` is empty). FeaturedPost: use Blogger default markup (custom includables did not render), selection is lost on Restore, rewrite only the image size path segment to s1600, hero pattern = accent border, badge, CTA aligned with image bottom, flush full-height image with gradient blend. Header logo image must be height-constrained in CSS.

### Comments
Minimalist compact rows, replies hidden per parent behind "Lihat N balasan", expanded replies nested with a left accent line. Links inside comment bodies become plain text (anti-spam innerlink), including later-loaded comments. Remove the duplicate "Posting Komentar" heading/card and empty form card chrome; keep the compact input.

### Ads, media, icons
Ad slots are Layout HTML widgets: Top/Mid/Last in the main column, sidebar ad sticky. Homepage: Top + Sidebar only. Post: Top, Mid inside article, Last before comments. Static page: no Top/Mid/Last by default. Slim reserved height (~90px). Lazy-load below-fold images; hero and logo eager. Social/share icons use fa-style codes on the bundled SVG sprite; share buttons icon-only with accessible names. Lightbox: capture image clicks and stop propagation so Blogger's own lightbox does not open a second popup.
