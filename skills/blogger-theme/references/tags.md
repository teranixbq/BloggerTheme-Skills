# Blogger Theme Tag Cheat Sheet

Quick reference for the tags and data names used most in current generation themes (`b:layoutsVersion='3'`, widget version 2). Scope matters: a data name only works inside the widget or includable that receives it.

## Structure tags

- `<b:skin>` — the one CSS block, in the head, inside CDATA. Theme Designer `<Variable>` definitions sit at its top inside a CSS comment with double quoted attributes, used as `$(name)` in CSS.
- `<b:template-skin>` — CSS for the Layout editor only, scoped under `body#layout`.
- `<b:section id='sidebar' name='Sidebar' showaddelement='yes' preferred='yes'>` — a layout area. Contains widgets only. Attributes: `id` required, `class`, `name`, `maxwidgets`, `showaddelement`, `preferred`, `growth`.
- `<b:widget id='Blog1' type='Blog' locked='true' version='2' visible='true'>` — one page element inside a section. Attributes: `id` and `type` required, `title`, `locked`, `visible`, `mobile`.
- `<b:includable id='main'>` — a named markup fragment inside a widget. Every customized widget needs `main`. Add `var='post'` when it receives data.
- `<b:include name='postCard' data='post'/>` — render an includable, optionally passing data and a `cond`.
- `<b:loop values='data:posts' var='post'>` — repeat markup over a list. Optional `index` and `reverse`.
- `<b:if cond='...'>` with `<b:elseif cond='...'/>` and `<b:else/>` separators — conditional markup. Escape `<` in conditions as `&lt;`.
- `<b:class cond='data:view.isHomepage' name='home-view'/>` — add a class to the parent element when the condition holds. Useful on `<body>`.
- `<b:widget-settings>` and `<b:widget-setting name='...'>` — stored settings inside a widget. Preserve them when editing an existing theme.

## Common widget types

- `Header` — blog title, description, and optional header image. Data in scope: `data:title`, `data:description`, `data:imagePlacement`, `data:sourceUrl`.
- `Blog` — the posts. Data in scope: `data:posts`, `data:newerPageUrl`, `data:olderPageUrl`, `data:navMessage`, `data:messages.*`.
- `LinkList` — owner edited menu links. Data in scope: `data:links` with `data:link.name` and `data:link.target`.
- `PageList` — static pages menu. Data in scope: `data:pages` with `data:page.title` and `data:page.href`.
- `Label` — label list or cloud. Data in scope: `data:labels` with `data:label.name`, `data:label.url`, `data:label.count`.
- `BlogArchive`, `PopularPosts`, `FeaturedPost`, `BlogSearch`, `Profile`, `FollowByEmail`, `AdSense`, `HTML`, `Image`, `Text`, `ContactForm` — standard gadgets. Style them generically when a section accepts added gadgets.

## Page type flags (`data:view`)

- `data:view.isHomepage` — the front page.
- `data:view.isMultipleItems` — any list page: home, label, search, archive.
- `data:view.isSingleItem` — one post or one static page.
- `data:view.isPost` and `data:view.isPage` — tell posts and static pages apart.
- `data:view.isLabelSearch`, `data:view.isSearch`, `data:view.isArchive` — list subtypes. Label name at `data:view.search.label.escaped`.
- `data:view.isError` — the 404 page. Message text at `data:navMessage` inside the Blog widget.
- `data:view.title.escaped` — safe page title for the `<title>` tag.
- `data:view.description` — page description when Blogger has one.

## Blog and post data

- `data:blog.title`, `data:blog.homepageUrl`, `data:blog.canonicalUrl`, `data:blog.locale`, `data:blog.languageDirection`, `data:blog.metaDescription`.
- `data:post.title`, `data:post.url`, `data:post.body`, `data:post.date`, `data:post.date.iso8601`, `data:post.author.name`.
- `data:post.snippets.short` and `data:post.snippets.long` — list excerpts.
- `data:post.featuredImage` — first image URL when present. Resize with `resizeImage(data:post.featuredImage, 640, "16:9")`.
- `data:post.labels` — loop with `data:label.name` and `data:label.url`.
- `data:post.numberOfComments`, `data:post.commentUrl`, `data:post.allowComments` — comment entry points. Verify against the target theme before relying on comment markup details.
- `data:messages.newerPosts`, `data:messages.olderPosts`, `data:messages.noResultsFound` — Blogger UI texts in the blog language.

## Expressions

- Attribute values from data: `expr:href='data:post.url'`, `expr:src='...'`, `expr:alt='data:post.title'`, `expr:class='...'`.
- Comparisons and logic in `cond`: `data:view.isPost`, `data:posts.empty`, `data:title`, combined with `and`, `or`, `not`.
- String building uses `+` inside expressions. Keep expressions simple enough to debug in the Edit HTML error message.
- Ternary form exists in Blogger expressions, but prefer `b:if` when the two branches are markup, and ternary only for short attribute values you have tested.

## XML traps

- `&copy;`, `&nbsp;`, and other HTML entities are invalid. Use `&#169;`, `&#160;`, or the literal UTF-8 character.
- A bare `&` in a URL or text must be `&amp;`.
- Boolean attributes need values: `checked='checked'`, `disabled='disabled'`, `selected='selected'`.
- CSS and JavaScript belong in CDATA. The sequence `]]>` must not appear inside the CDATA content.
- Comments in the theme are XML comments. Do not put `--` inside them.
