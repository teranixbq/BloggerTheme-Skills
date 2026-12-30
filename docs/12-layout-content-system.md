# Layout and Content System

Learned from the FlowMinima template build session, 2026-05-06.

Scope first: these notes serve a real Blogger blog template, not a landing page. The non negotiable core is the Blog widget rendering posts on the homepage, label, search, and archive views, a single post page with comments, static pages, pager navigation, and a 404 view. Hero sections, collections, and other homepage blocks are additions around that core, never a replacement for it. A theme whose homepage looks finished but whose post page, comments, or pager are missing is not a blog template.

A freshly uploaded custom theme often shows an empty homepage. That is usually not a bug. The XML is only the visual shell. Real content enters through two mechanisms: Layout widgets the owner edits, and blog posts the theme loops over. A theme that does not plan for both ships looking broken.

## Widgets versus posts

- **Layout widgets** hold static content that rarely changes: hero text and image, brand story, footer details, navigation links. The owner edits them in Layout, and their content survives theme updates.
- **Posts** hold content that grows: products, articles, collections. Each post has its own URL, featured image, and search presence. Labels decide which homepage section a post appears in.

Decide per section before building. A product collection as hardcoded widgets cannot grow. A hero headline as a post wastes a URL and confuses the owner.

## Smart fallback

A widget defined in XML exists in Layout immediately, but its content is empty until the owner edits it. Render demo content while it is empty, and let real content replace it automatically:

```xml
<b:if cond='data:content != ""'>
  <data:content/>
<b:else/>
  Elegant default demo text
</b:if>
```

The same pattern covers label driven sections: when no post carries the section label yet, show a few mock cards as a preview. The mock content disappears by itself once the first labeled post is published. Tell the owner this is by design, or they will report it as a bug.

## Label driven homepage sections

Homepage sections can be filled from posts by label, for example a collection section from the `Product` label and a journal section from `Journal`. Sub categories come from additional labels on the same post. Document the label names in the theme README, because the owner cannot discover them from the dashboard.

## Setup order for a new blog

Ship this sequence with the theme. It turns an empty shell into a full homepage:

1. Upload the theme XML.
2. Set the blog title in Settings. The Header widget picks it up automatically.
3. Open Layout and edit every Text and Image widget.
4. Publish a few posts with the section labels and featured images.
5. Open the live blog and check every section filled.

## Gotchas

- A `b:section` is an area shown in Layout. A `b:widget` is the editable item inside it. A widget with `locked='yes'` cannot be removed or moved by the owner, so lock only what must never move.
- An Image widget renders a plain `img`. Apply shape and hover styling to the wrapper container in the XML, so the effect survives when the owner swaps the image in Layout.
- LinkList entries can carry extra data in a documented format, such as `Name [icon_name]`, split in the template with Blogger substring expressions. Document the format where the owner edits it, and degrade gracefully when the bracket part is missing.
- Multiple Blog widgets in one template, each filtering by label, is an uncommon pattern. Whether Blogger v3 fully supports it needs verification on a real blog before relying on it. The fallback is one Blog widget with nested conditions.
