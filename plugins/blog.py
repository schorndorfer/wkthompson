#!/usr/bin/env python3
"""MyST plugin: a `blog-posts` directive that lists posts/*.md, newest first.

Each post needs `title` and `date: YYYY-MM-DD` in its frontmatter;
`description` and `authors` (one name, on the same line) are optional. Standard library only.

After `myst build --html`, run `python3 plugins/blog.py --feed _build/html`
to write the RSS feed (feed.xml) into the built site.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import date, datetime, time, timezone
from email.utils import format_datetime
from pathlib import Path

POSTS = Path(__file__).resolve().parent.parent / "posts"
SITE = "https://wkthompson.com"
FEED_TITLE = "Common Ground"
FEED_DESCRIPTION = "Posts from Will Thompson's site"
ATOM = "http://www.w3.org/2005/Atom"
DC = "http://purl.org/dc/elements/1.1/"
SPEC = {
    "name": "Blog",
    "directives": [{"name": "blog-posts", "doc": "List blog posts, newest first."}],
}


def frontmatter(path):
    """Read simple one-line `key: value` pairs from a post's frontmatter."""
    match = re.match(r"---\s*\n(.*?)\n---", path.read_text(encoding="utf-8"), re.S)
    pairs = re.findall(r"^(\w+):[ \t]*(.+)$", match[1] if match else "", re.M)
    meta = {key: value.strip().strip("\"'") for key, value in pairs}
    if "title" not in meta or "date" not in meta:
        sys.exit(f"{path.name}: posts need a title and a date in their frontmatter")
    meta["date"] = date.fromisoformat(meta["date"])
    return meta


def text(value):
    return {"type": "text", "value": value}


def card(path, meta):
    day = meta["date"]
    byline = f"{day:%B} {day.day}, {day.year}"
    if "authors" in meta:
        byline += f" · by {meta['authors']}"
    children = [
        {"type": "cardTitle", "children": [text(meta["title"])]},
        {"type": "paragraph", "children": [text(byline)]},
    ]
    if "description" in meta:
        children.append({"type": "paragraph", "children": [text(meta["description"])]})
    return {"type": "card", "url": f"/posts/{path.name}", "children": children}


def load_posts():
    posts = [(path, frontmatter(path)) for path in POSTS.glob("*.md")]
    return sorted(posts, key=lambda post: (post[1]["date"], post[0].name), reverse=True)


def listing():
    return [card(*post) for post in load_posts()]


def write_feed(html_dir):
    """Write feed.xml, taking each post's address from MyST's build output."""
    pages = [json.loads(p.read_text(encoding="utf-8")) for p in html_dir.glob("*.json")]
    slugs = {page["location"]: page["slug"] for page in pages if page.get("location")}

    ET.register_namespace("atom", ATOM)
    ET.register_namespace("dc", DC)
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")
    for tag, value in [
        ("title", FEED_TITLE),
        ("link", f"{SITE}/blog/"),
        ("description", FEED_DESCRIPTION),
        ("language", "en"),
    ]:
        ET.SubElement(channel, tag).text = value
    ET.SubElement(
        channel,
        f"{{{ATOM}}}link",
        href=f"{SITE}/feed.xml",
        rel="self",
        type="application/rss+xml",
    )
    for path, meta in load_posts():
        url = f"{SITE}/{slugs[f'/posts/{path.name}']}/"
        published = datetime.combine(meta["date"], time(12), timezone.utc)
        item = ET.SubElement(channel, "item")
        ET.SubElement(item, "title").text = meta["title"]
        ET.SubElement(item, "link").text = url
        ET.SubElement(item, "guid").text = url
        ET.SubElement(item, "pubDate").text = format_datetime(published)
        if "authors" in meta:
            ET.SubElement(item, f"{{{DC}}}creator").text = meta["authors"]
        if "description" in meta:
            ET.SubElement(item, "description").text = meta["description"]
    ET.indent(rss)
    ET.ElementTree(rss).write(
        html_dir / "feed.xml", encoding="utf-8", xml_declaration=True
    )


if __name__ == "__main__":
    if "--feed" in sys.argv:
        write_feed(Path(sys.argv[sys.argv.index("--feed") + 1]))
    elif "--directive" in sys.argv:
        json.load(sys.stdin)
        print(json.dumps(listing()))
    else:
        print(json.dumps(SPEC))
