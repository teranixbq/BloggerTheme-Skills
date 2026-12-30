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
