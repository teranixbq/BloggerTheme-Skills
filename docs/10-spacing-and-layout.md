# Spacing and Layout Rhythm

Most "this looks off" feedback on a theme is spacing, not color. Elements that touch each other, gaps that change size for no reason, and padding that differs between sibling cards read as sloppy even when every color is right.

## One spacing scale

Pick a scale and use only its steps. An 8 point scale covers almost everything:

```css
:root{
  --s1:4px; --s2:8px; --s3:12px; --s4:16px;
  --s5:24px; --s6:32px; --s7:48px; --s8:64px;
}
```

- Inside a component: 8 to 16px. Icon to label, title to meta, chip padding.
- Card padding: 16px on mobile, 20 to 24px on desktop. Every card in a list uses the same padding.
- Between components: 16 to 24px. Card to card, sub menu to content, heading to list.
- Between sections: 32 to 48px. The gap before a section heading is larger than the gap after it, so the heading belongs to what follows.

## Rules that prevent the common bugs

- Nothing touches. If two blocks are separate components, there is a visible gap from the scale between them, including under a header and above a footer.
- A full bleed image sits flush with its card edges. Padding around an image inside a card only works when it is deliberate and equal on all sides.
- Container padding is horizontal only. Vertical rhythm comes from section margins, so stacked sections do not double their gaps.
- Beware shorthand resets. `padding: 12px 0` on an element that also carries the container class erases the container horizontal padding and pushes content to the screen edge. Set `padding-top` and `padding-bottom` when the horizontal padding comes from elsewhere.
- Margins collapse, padding does not. Use padding inside components and margin between them, and check the first and last child of every list.
- Mobile keeps the same scale with smaller steps: section gap 24px instead of 48px, card padding 16px instead of 24px, page edge 16px. Content never touches the screen edge.
- Sticky elements reserve their height. A sticky header or sub menu must not cover the first heading when the page loads or when an anchor jumps.

## Checking spacing

Screenshot the page at desktop and mobile widths and look only at gaps. Every gap should be explainable as a scale step. If two gaps that play the same role differ, one of them is a bug.
