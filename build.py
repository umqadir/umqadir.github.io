#!/usr/bin/env python3
"""Render content.md and writing.md into index.html via template.html.

content.md (projects, left column) is the single source of truth for both
this site and the profile README at github.com/umqadir/umqadir (synced by a
workflow there). writing.md (right column) is used by this site only.
"""
from pathlib import Path

import markdown

here = Path(__file__).parent


def render(name):
    return markdown.markdown((here / name).read_text())


html = (
    (here / "template.html").read_text()
    .replace("{{ content }}", render("content.md"))
    .replace("{{ writing }}", render("writing.md"))
)
(here / "index.html").write_text(html)
print(f"wrote index.html ({len(html)} bytes)")
