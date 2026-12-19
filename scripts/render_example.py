#!/usr/bin/env python3
"""Render the known local sample templates; no networking or ESP integration."""
from html import escape
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TOK = re.compile(r"{{([a-z][a-z0-9_]*)}}")
URL_FIELDS = {"feature_url", "unsubscribe_url"}

def render(source, values, *, html=False):
    if type(values) is not dict or set(TOK.findall(source)) != values.keys():
        raise ValueError("Values must exactly match the template's token names.")
    for key, value in values.items():
        if type(value) is not str or not value.strip() or len(value) > 1500 or any(ord(c) < 32 for c in value):
            raise ValueError(f"Invalid text value for {key}.")
        if key in URL_FIELDS:
            url = urlsplit(value)
            if (url.scheme != "https" or not url.hostname or url.username or
                url.password or any(c in value for c in '\\ <>"\'')):
                raise ValueError(f"Expected an HTTPS destination for {key}.")
    return TOK.sub(lambda m: escape(values[m[1]], quote=True) if html else values[m[1]], source)

def main(argv):
    if len(argv) != 2:
        print("Usage: render_example.py VALUES_JSON OUTPUT_DIR", file=sys.stderr)
        return 2
    input_path, out = map(Path, argv)
    try:
        values = json.loads(input_path.read_text(encoding="utf-8"))
        rendered = {}
        for ext in ("html", "txt"):
            source = (ROOT/"examples"/f"newsletter.template.{ext}").read_text(encoding="utf-8")
            rendered[ext] = render(source, values, html=(ext == "html"))
        out.mkdir(parents=True, exist_ok=True)
        for ext, content in rendered.items():
            (out/f"newsletter.{ext}").write_text(content, encoding="utf-8")
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
