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
