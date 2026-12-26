#!/usr/bin/env python3
"""MyST plugin: a `blog-posts` directive that lists posts/*.md, newest first.

Each post needs `title` and `date: YYYY-MM-DD` in its frontmatter;
`description` is optional. Standard library only.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

POSTS = Path(__file__).resolve().parent.parent / "posts"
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
    children = [
        {"type": "cardTitle", "children": [text(meta["title"])]},
        {"type": "paragraph", "children": [text(f"{day:%B} {day.day}, {day.year}")]},
    ]
    if "description" in meta:
        children.append({"type": "paragraph", "children": [text(meta["description"])]})
    return {"type": "card", "url": f"/posts/{path.name}", "children": children}


def listing():
    posts = [(path, frontmatter(path)) for path in POSTS.glob("*.md")]
    posts.sort(key=lambda post: (post[1]["date"], post[0].name), reverse=True)
    return [card(*post) for post in posts]


if __name__ == "__main__":
    if "--directive" in sys.argv:
        json.load(sys.stdin)
        print(json.dumps(listing()))
    else:
        print(json.dumps(SPEC))
