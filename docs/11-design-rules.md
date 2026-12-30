# Design Rules Learned in Practice

These rules came out of building a real game blog theme with the owner reviewing screenshots at every step. They are written as checks, because each one was a real defect first.

## Process

- Prototype before XML. Show the design as images at desktop and mobile widths, homepage and post page, light and dark, before writing theme code.
- Dummy content must be realistic and match the structure. Clicking Hero shows hero articles, clicking a sub menu filters to that sub topic. A prototype whose labels lie about their content teaches the owner nothing.
- Iterate in small visible steps. One change, new screenshots, owner judgment. Never claim a fix without a fresh screenshot that proves it, in both modes and both widths.
- Take identity from the owner's own site when one exists: its colors, its labels, its real articles. A palette invented from defaults looks generated.

## Anti slop

- No gradient text, no glow everywhere, no glass on every surface, no pill shapes on every element. Solid colors with a written reason.
- One accent color at the key moment. Five colors everywhere means no hierarchy.
- Cards in a list may differ by role: one featured story large, the rest as editorial rows. Identical cards flatten content.

## Navigation

- One navbar: logo left, at most six menu items, icon buttons right, active item underlined. No large search box in the bar.
- A sub header earns its place only when its function differs from the navbar: filtering inside the current section, an info bar, or a breadcrumb. A sub header repeating navbar labels is clutter.
- Sub menu items must read as a control. A segmented capsule with a solid active item beats a row of plain text links where active differs only by a faint color.
- Mobile menu collapses behind a hamburger into a drawer holding search and the menu list.

## Spacing

- One scale for padding and margin: 4, 8, 12, 16, 24, 32, 48, 64.
- Nothing touches. Header to sub menu, sub menu to content, card to card each get a visible gap.
- Shorthand resets are a real bug class. `padding: 0 14px` written after a component rule erases its vertical padding. Check cascade order and specificity, then screenshot.
- Full bleed images sit flush with card edges. A white frame around an image is a decision, not an accident.

## Typography

- Default font is the system sans stack. Optional open licensed packs live in `fonts/` with licenses, loaded only when identity needs them.
- Headline sizes are set per breakpoint. Desktop sizes on a phone break the layout: featured 34 to 22, post title 42 to 27, row title 20 to 15.
- Mobile header shrinks with the type: smaller logo, icon only actions.

## Light and dark mode

- Both modes are designed and screenshotted. A toggle that only changes the background is unfinished.
- A constant colored brand bar in both modes is a valid identity choice. The palette does not have to go rigid all white in light mode.
- Never paint a surface with the text color variable. It flips in dark mode and the header turns white.
- Write text color explicitly on every surface. Inherited color from the surrounding app or theme leaks in and produces white text on white cards.

## Icons and motion

- Bundle open source icons as an inline SVG sprite, only the icons used, license noted. No icon font, no CDN.
- Animate icons to explain state: moon to sun on mode toggle, hamburger to close, press feedback on icon buttons. Durations 200 to 450 milliseconds, one easing, off under reduced motion.

## Frontend layers

- A Blogger theme is frontend work in one file: HTML structure, CSS in the skin, JavaScript in one CDATA block.
- Vanilla JavaScript by default. jQuery only when a real component needs it, pinned, deferred, reason written down.
- Minify the shipped CSS and JavaScript, measure the final XML, and state the size budget before building.
