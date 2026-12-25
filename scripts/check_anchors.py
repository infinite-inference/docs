#!/usr/bin/env python3
"""Check that every internal link in the docs opens a page and a section that exist.

    python3 scripts/check_anchors.py      # prints each broken link, exits 1 if there is one

Mintlify builds a section's id from its heading and keeps an apostrophe as a
curly one (`can't` -> `can’t`), so a link typed without it opens the top of the
page. Either leave the apostrophe out of a heading that is linked to, or link to
it as `#…%E2%80%99…`.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
#: Pages the build generates from api-reference/openapi.json have no file here.
GENERATED = "/api-reference/"
FENCE = re.compile(r"^(\s*)(```+|~~~+).*?^\s*\2\s*$", re.M | re.S)
COMMENT = re.compile(r"\{/\*.*?\*/\}", re.S)
LINK = re.compile(r"\]\(\s*((?:/|#)[^)\s]*)|(?:href|to)=\"((?:/|#)[^\"]*)\"")


def heading_id(text: str) -> str:
    """The id Mintlify gives a heading."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*]", "", text).strip().lower().replace("'", "’")
    text = re.sub(r"(?<=\w)\.(?=\w)", "-", text)
    text = re.sub(r"[^\w\s’/—-]", "", text)
    return re.sub(r"[\s-]+", "-", text).strip("-")


def ids_in(text: str) -> set[str]:
    out: dict[str, int] = {}
    ids = set()
    for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*$", FENCE.sub("", text), re.M):
        base = heading_id(m.group(1))
        n = out.get(base, 0)
        out[base] = n + 1
        ids.add(base if n == 0 else f"{base}-{n + 1}")
    ids |= set(re.findall(r"\bid=\"([^\"]+)\"", text))
    ids |= {heading_id(t) for t in re.findall(r"<(?:Accordion|Step|Tab|ParamField|ResponseField|Update)\b[^>]*?\b(?:title|label)=\"([^\"]+)\"", text)}
    return ids


def main() -> int:
    pages = {}
    for path in ROOT.rglob("*.mdx"):
        rel = path.relative_to(ROOT).with_suffix("").as_posix()
        if rel.startswith(("node_modules/", "snippets/")):
            continue
        pages["/" + rel] = path.read_text()
    ids = {url: ids_in(text) for url, text in pages.items()}
    redirects = {r["source"]: r["destination"] for r in json.loads((ROOT / "docs.json").read_text()).get("redirects", [])}

    broken = []
    for url, text in sorted(pages.items()):
        for m in LINK.finditer(COMMENT.sub("", FENCE.sub("", text))):
            link = m.group(1) or m.group(2)
            target, _, anchor = link.partition("#")
            target = redirects.get(target, target).split("?")[0].rstrip("/") or (url if link.startswith("#") else "/index")
            if target.startswith(GENERATED) and target not in pages:
                continue
            if target not in pages:
                if not (ROOT / target.lstrip("/")).exists():
                    broken.append(f"{url}: {link} (no such page)")
            elif anchor and urllib.parse.unquote(anchor) not in ids[target]:
                broken.append(f"{url}: {link} (no such section)")
    print("\n".join(broken) or f"{len(pages)} pages, every internal link opens")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
