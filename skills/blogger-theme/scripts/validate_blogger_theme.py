#!/usr/bin/env python3
"""Validate a Blogger theme XML file before installing it.

Checks XML well-formedness plus the Blogger-specific rules that most often
make Edit HTML refuse a theme: namespaces, exactly one b:skin, unique
section/widget ids, a Blog widget, sections containing only widgets, and
HTML entities that XML does not know.
"""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = {
    "b": "http://www.google.com/2005/gml/b",
    "data": "http://www.google.com/2005/gml/data",
    "expr": "http://www.google.com/2005/gml/expr",
}
HTML_ENTITIES = re.compile(
    r"&(copy|nbsp|mdash|ndash|hellip|laquo|raquo|reg|trade|bull|middot|"
    r"lsquo|rsquo|ldquo|rdquo|eacute|agrave|ccedil);"
)


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_blogger_theme.py <theme.xml>")
        return 2
    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []
    warnings: list[str] = []

    for match in HTML_ENTITIES.finditer(text):
        line = text[: match.start()].count("\n") + 1
        errors.append(
            f"line {line}: HTML entity &{match.group(1)}; is invalid XML, "
            "use a numeric entity or the literal character"
        )

    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        print(f"ERROR: not well-formed XML: {exc}")
        for err in errors:
            print(f"ERROR: {err}")
        return 1

    if local(root.tag) != "html":
        errors.append(f"root element is <{local(root.tag)}>, expected <html>")

    for prefix, uri in NS.items():
        if f'xmlns:{prefix}="{uri}"' not in text and f"xmlns:{prefix}='{uri}'" not in text:
            errors.append(f"missing namespace xmlns:{prefix} on the <html> root")

    skins = root.findall(".//b:skin", NS)
    if len(skins) != 1:
        errors.append(f"expected exactly one <b:skin>, found {len(skins)}")

    if not root.findall(".//b:template-skin", NS):
        warnings.append("no <b:template-skin>: the Layout editor will look unstyled")

    sections = root.findall(".//b:section", NS)
    widgets = root.findall(".//b:widget", NS)
    if not sections:
        errors.append("no <b:section> found")
    if not widgets:
        errors.append("no <b:widget> found")

    seen: dict[str, str] = {}
    for kind, elements in (("section", sections), ("widget", widgets)):
        for el in elements:
            el_id = el.get("id")
            if not el_id:
                errors.append(f"<b:{kind}> without an id")
                continue
            if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", el_id):
                warnings.append(f"{kind} id '{el_id}' should be letters and numbers only")
            if el_id in seen:
                errors.append(f"duplicate id '{el_id}' on {seen[el_id]} and {kind}")
            seen[el_id] = kind

    blog_widgets = [w for w in widgets if w.get("type") == "Blog"]
    if not blog_widgets:
        errors.append("no Blog widget: posts will not render")
    for widget in blog_widgets:
        mains = [
            inc for inc in widget.findall("b:includable", NS) if inc.get("id") == "main"
        ]
        if not mains:
            warnings.append(
                f"Blog widget '{widget.get('id')}' has no main includable, "
                "Blogger default markup will be used"
            )

    for section in sections:
        for child in section:
            if local(child.tag) != "widget":
                errors.append(
                    f"section '{section.get('id')}' contains <{local(child.tag)}>, "
                    "sections may contain widgets only"
                )

    for widget in widgets:
        if not widget.get("type"):
            errors.append(f"widget '{widget.get('id')}' without a type")

    if "all-head-content" not in text:
        warnings.append(
            "no all-head-content include: canonical, feeds, and Open Graph "
            "tags must be written by hand"
        )
    if "data:view.isError" not in text:
        warnings.append("no data:view.isError branch: the 404 page is unhandled")
    if "data:posts.empty" not in text:
        warnings.append("no data:posts.empty branch: empty search results are unhandled")
    if "comments" not in text and "commentPicker" not in text:
        warnings.append("no comments markup: the single post page has no comment section")
    if "olderPageUrl" not in text and "newerPageUrl" not in text:
        warnings.append("no pager links: readers cannot move between post list pages")
    if "data:view.isLabelSearch" not in text and "data:view.isSearch" not in text:
        warnings.append("no label or search view handling: archive pages use the default list")

    for warn in warnings:
        print(f"WARN: {warn}")
    for err in errors:
        print(f"ERROR: {err}")
    if errors:
        print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(
        f"OK: valid Blogger theme structure "
        f"({len(sections)} sections, {len(widgets)} widgets, {len(warnings)} warning(s))"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
