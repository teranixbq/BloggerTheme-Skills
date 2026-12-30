# Typography and Fonts

## Default: system sans

The default font stack is the operating system sans. It costs zero requests, renders instantly, and looks native on every phone:

```css
font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
```

Ship a web font only when the blog identity needs it. A font is a design decision with a reason, not a default.

## Optional font packs in this repo

The `fonts/` folder holds small open licensed font packs that a theme can opt into:

- `fonts/plus-jakarta-sans/` — Plus Jakarta Sans, designed in Indonesia, SIL Open Font License. Latin subset woff2, about 12 KB per weight.
- `fonts/inter/` — Inter, SIL Open Font License. Latin subset woff2, about 24 KB per weight.

Each pack keeps its LICENSE file next to the font files. Only add fonts whose license allows redistribution and web embedding, and keep the license with the files.

## Using a font pack in a Blogger theme

Blogger has no file hosting for themes, so a font reaches the reader one of three ways:

1. **CDN from this repo.** Serve the woff2 through a GitHub CDN mirror such as jsDelivr and declare it with @font-face. Pin a commit or tag in the URL so the file never changes under a live blog.
2. **Base64 embedded.** Embed one weight as a data URI inside the skin. This works offline and survives any host change, but a 12 KB woff2 becomes about 16 KB of XML. Acceptable for one or two weights, wasteful for a family.
3. **Google Fonts.** One stylesheet link with display=swap. Simple, but it is a third party request and the owner cannot pin the exact file.

Whichever route, load only the weights used, usually 400 and 700, add `font-display: swap`, and keep the system sans stack as the fallback so text never waits for the font.

## Type scale

Set sizes per breakpoint. A desktop headline size pasted onto a phone is the most common mobile layout bug in Blogger themes.

| Element | Desktop | Mobile |
| --- | --- | --- |
| Featured headline | 34px | 22px |
| Post title | 42px | 27px |
| Card or row title | 20px | 15px |
| Body text | 17px | 16px |
| Meta and labels | 14px | 12.5px |
| Logo | 30px | 22px |

- Line height: 1.15 to 1.25 for headlines, 1.6 to 1.7 for body text.
- Letter spacing slightly negative on large headlines, normal everywhere else.
- Long Indonesian titles must wrap inside their card at 360px width without pushing the layout sideways.
