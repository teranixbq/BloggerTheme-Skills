# Frontend Integration: CSS, HTML, JavaScript, jQuery, and Icons

A Blogger theme is one XML file, but building it is frontend work. The XML holds the structure, the skin holds the CSS, and script blocks hold the behavior. Treat each layer with the same discipline as a normal web project, then compile everything into the single file Blogger accepts.

## CSS architecture

- Write CSS in layers: variables and base, layout, components, page types, responsive rules, print. Keep one naming scheme for components so a class name tells you where it belongs.
- Drive light and dark mode from CSS variables. One class on the body flips the theme, and Theme Designer variables feed the same custom properties.
- Prefer solid colors with a written reason. Gradient text, glow on every element, glass on every surface, and pill shapes everywhere are defaults that make a theme look generated. One accent color used at the key moment beats five colors used everywhere.
- Minify the shipped CSS. Keep a readable source while developing, then strip comments and whitespace for the XML the owner installs. State the size budget before building and measure the result.

## HTML inside widgets

- Semantic landmarks first: header, nav, main, article, aside, footer. One h1 per page.
- Every control is a real button or link with an accessible name. Icon-only buttons carry an aria-label.
- Images carry width and height or an aspect ratio, real alt text, and lazy loading only below the fold.

## JavaScript, with or without jQuery

- Default to vanilla JavaScript. Dark mode, table of contents, copy link, menu toggle, and related posts from the feed are all small enough without a library.
- jQuery is allowed when the theme genuinely needs it, for example a large interactive component the owner already depends on. Then load one pinned version, defer it, and write the reason in the theme notes. Never load jQuery plus three plugins for a menu toggle.
- One script block at the end of the body, wrapped in CDATA, guarded so a missing element never throws and blocks the rest.
- Respect prefers-reduced-motion. Motion guides attention to one moment, it does not loop forever.
- Never ship encrypted or obfuscated JavaScript. The owner must be able to read every line that runs on their blog.

## Open source icons, bundled

- Bundle icons as an inline SVG sprite inside the theme: one hidden svg element with a symbol per icon, referenced with use elements. No icon font, no CDN request, no extra file for Blogger to reject.
- Include only the icons the theme actually uses. A full icon set is weight the reader pays for on every page.
- Use a set with a permissive license and keep the license note in the theme comment. Lucide is ISC licensed, Tabler Icons and Heroicons and Phosphor are MIT licensed, Simple Icons is CC0 for the icons themselves while brand marks stay with their owners.
- Stroke icons inherit currentColor, so one sprite serves light mode, dark mode, and hover states without extra CSS.
- Icons must be relevant to the action they label. Search, menu, moon and sun, clock, share, and download earn their place. Decorative sparkles and lightning bolts do not.

## Build order

1. Prototype the design as plain HTML and CSS with dummy content, and review screenshots at desktop and mobile widths before writing XML.
2. Convert areas to sections and widgets, static cards to the Blog loop, and menus to LinkList widgets.
3. Move CSS into the skin, JavaScript into one CDATA block, and icons into the sprite.
4. Minify, validate, then test on a throwaway blog.

## Icon animation

Animate icons to explain state, not to decorate. Three patterns cover most themes:

- **Mode toggle:** moon and sun stacked in one button, crossfading with a quarter turn rotation when the theme flips. The icon shows the mode you will get or the mode you are in, consistently.
- **Hamburger to close:** three bars built from spans, outer bars rotate into an X and the middle bar fades. The drawer slides with a max-height or transform transition at the same duration.
- **Press feedback:** icon buttons scale slightly on hover and press. Small, fast, and identical across the header.

Keep durations between 200 and 450 milliseconds, use one easing curve, and turn all of it off under `prefers-reduced-motion: reduce`. Design the header for both modes on purpose. A constant colored brand bar in both modes is a valid identity choice, and it keeps the palette from going rigid all white in light mode. What reads as unfinished is a header nobody decided about, not a dark bar that was chosen.
