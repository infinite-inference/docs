#!/usr/bin/env python3
"""Write the "Every other code" table of v2/errors.mdx from the API's own list.

    python3 scripts/error_codes.py                 # reads the live schema
    python3 scripts/error_codes.py schema.json     # or a saved one
    python3 scripts/error_codes.py --check         # exits 1 when the page is behind

GET /v2/schema carries every error code a customer's key can meet, in
info.x-error-codes. A code the page already explains in a table of its own is
left out here, so moving a code up only needs its row in that table.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
import urllib.request

PAGE = pathlib.Path(__file__).resolve().parent.parent / "v2" / "errors.mdx"
SCHEMA = "https://sandbox.voice.miraiminds.co/v2/schema"
START, END = "{/* ERROR-CODES:START (scripts/error_codes.py) */}", "{/* ERROR-CODES:END */}"
#: Answered by the gateway in front of the API, so the schema does not have them.
GATEWAY = {
    "chunk_too_large": {"status": [413], "when": "A part of a voice recording is over 16 MiB.",
                        "fix": "Send it in parts of 16 MiB."},
    "clip_too_large": {"status": [413], "when": "A voice clip is over 16 MB.",
                       "fix": "Trim it, or save it as MP3."},
    "method_not_allowed": {"status": [405], "when": "The path exists, but not with this method.",
                           "fix": "Read message; it lists the methods the path takes."},
    "overview_unavailable": {"status": [503], "when": "The campaign's overview can't be built right now.",
                             "fix": "Retry shortly."},
}
CODE_WORDS = r"\b(message|request_id|missing_chunks|activates_at|cursor|Retry-After|Mirai-Workspace|internal|request_too_large)\b"


def table(codes: dict, page: str) -> str:
    explained = set(re.findall(r"^\| `([a-z0-9_]+)`(?:,|`| |$)", page, re.M))
    rows = ["| `error.code` | Status | When | Fix |", "| :--- | :--- | :--- | :--- |"]
    for code in sorted(set(codes) - explained):
        entry = codes[code]
        when, fix = (re.sub(CODE_WORDS, r"`\1`", entry[k]).replace("|", "\\|") for k in ("when", "fix"))
        rows.append(f"| `{code}` | {', '.join(f'`{s}`' for s in entry['status'])} | {when} | {fix} |")
    return "\n".join(rows)


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--check"]
    raw = pathlib.Path(args[0]).read_bytes() if args else urllib.request.urlopen(SCHEMA, timeout=30).read()
    codes = json.loads(raw)["info"].get("x-error-codes")
    if not codes:
        print("the schema has no info.x-error-codes yet")
        return 1
    page = PAGE.read_text()
    head, rest = page.split(START)
    _, tail = rest.split(END)
    fresh = head + START + "\n\n" + table({**codes, **GATEWAY}, head + tail) + "\n\n" + END + tail
    if fresh == page:
        return 0
    if "--check" in sys.argv:
        print("v2/errors.mdx is behind the API: run python3 scripts/error_codes.py")
        return 1
    PAGE.write_text(fresh)
    return 0


if __name__ == "__main__":
    sys.exit(main())
