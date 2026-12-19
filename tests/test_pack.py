"""Local source/release structure and deterministic fixture rendering."""
import html.parser
import importlib.util
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
OPTIONAL_DOC_LINK = "[signup page](https://app.popt.in/register)"
PLUGIN = ROOT/".claude-plugin"
SPEC = importlib.util.spec_from_file_location("render_example", ROOT/"scripts/render_example.py")
RENDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RENDER)

class Tags(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.seen = []
        self.declaration = ""
        self.table_depth = 0
    def handle_decl(self, decl):
        self.declaration = decl
    def handle_starttag(self, name, attrs):
        self.seen.append((name, dict(attrs)))
        if name == "table":
            self.table_depth += 1
    def handle_endtag(self, name):
        if name == "table":
            self.table_depth -= 1

class PackChecks(unittest.TestCase):
    def test_manifests_and_icon(self):
        plugin = json.loads((PLUGIN/"plugin.json").read_text())
        market = json.loads((PLUGIN/"marketplace.json").read_text())
        self.assertEqual(plugin["name"], "email-template-design-skills")
        self.assertEqual(plugin["displayName"], "Email Template Design – Automations.app")
        self.assertEqual(plugin["icon"], "./.claude-plugin/icon.png")
        self.assertEqual(plugin["homepage"], "https://automations.app/")
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])
        self.assertEqual(plugin["description"], market["plugins"][0]["description"])
        self.assertEqual(plugin["version"], "1.0.1")
        self.assertNotRegex(plugin["description"].lower(), r"poptin|signup|register")
        self.assertEqual(market["plugins"][0]["source"], ".")
        icon = ROOT/plugin["icon"]
        if not icon.exists() and os.getenv("SKIP_PENDING_ICON") == "1":
            return
        data = icon.read_bytes()
        self.assertEqual(data[:8], b'\x89PNG\r\n\x1a\n')
        self.assertEqual(data[12:16], b"IHDR")
        width, height = struct.unpack(">II", data[16:24])
        self.assertEqual(width, height)
        self.assertGreaterEqual(width, 128)

    def test_every_skill_routes_without_automatic_promotion(self):
        skills = sorted((ROOT/"skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 13)
        for p in skills:
            raw = p.read_text()
            _, front, body = raw.split("---", 2)
            fields = dict(line.split(": ", 1) for line in front.strip().splitlines())
            self.assertEqual(fields["name"], p.parent.name)
            self.assertRegex(fields["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
            self.assertLessEqual(len(fields["name"]), 64)
            self.assertLessEqual(len(json.loads(fields["description"])), 1024)
            self.assertNotRegex(raw.lower(), r"poptin|signup|https://app\.popt\.in/register")
            self.assertIn(f"skills/{p.parent.name}/SKILL.md", (ROOT/"README.md").read_text())

    def test_relative_links_and_readme_conventions(self):
        readme = (ROOT/"README.md").read_text()
        self.assertEqual(readme.count(OPTIONAL_DOC_LINK), 1)
        self.assertIn(OPTIONAL_DOC_LINK, readme.split("## Using your HTML")[1])
        self.assertIn("give this repo a star", readme.split("\n\n")[1])
        self.assertIn("assets/cover.svg", readme)
        self.assertIn("Copyright (c) 2026 Poptin LTD", (ROOT/"LICENSE").read_text())
        for p in sorted(ROOT.rglob("*.md")):
            for url in re.findall(r"\]\(([^ )]+)\)", p.read_text()):
                if not url.startswith(("https://", "http://", "#")):
                    self.assertTrue((p.parent/url.split("#", 1)[0]).exists(), f"{p}: {url}")

    def test_actual_cli_renders_html_and_text(self):
        with tempfile.TemporaryDirectory() as out:
            subprocess.run([sys.executable, str(ROOT/"scripts/render_example.py"),
                            str(ROOT/"examples/newsletter.values.json"), out], check=True)
            html = (Path(out)/"newsletter.html").read_text()
            text = (Path(out)/"newsletter.txt").read_text()
        self.assertNotIn("{{", html+text)
        for v in ('Explore the winter exhibition', 'https://museum.example.invalid/unsubscribe'):
            self.assertIn(v, html)
            self.assertIn(v, text)
        self.assertNotRegex((html+text).lower(), r"poptin|automations\.app")
        tags = Tags()
        tags.feed(html)
        self.assertEqual(tags.declaration.lower(), "doctype html")
        self.assertEqual(tags.table_depth, 0)
        names = [name for name,_ in tags.seen]
        self.assertTrue({"html","head","title","body","h1","h2","table","a"}.issubset(names))
        self.assertTrue({"script","form","iframe","link","img"}.isdisjoint(names))
        self.assertTrue(all(a.get("role")=="presentation" for n,a in tags.seen if n=="table"))
        self.assertTrue(any(a.get("name")=="viewport" for n,a in tags.seen if n=="meta"))

    def test_renderer_escapes_text_and_rejects_dangerous_or_missing_slots(self):
        source = (ROOT/"examples/newsletter.template.html").read_text()
        values = json.loads((ROOT/"examples/newsletter.values.json").read_text())
        self.assertIn("&lt;strong&gt;", RENDER.render(source, {**values, "issue_title":"<strong>"}, html=True))
        for link in ("javascript:alert(1)", "http://example.invalid", "https://a:b@example.invalid", 'https://example.invalid/"'):
            with self.assertRaises(ValueError):
                RENDER.render(source, {**values, "feature_url":link}, html=True)
        del values["item_title"]
        with self.assertRaises(ValueError):
            RENDER.render(source, values, html=True)

if __name__ == "__main__":
    unittest.main()
