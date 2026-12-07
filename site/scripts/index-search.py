"""Index the main text of each rendered website page."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.body = []
        self.in_title = False
        self.in_main = False
        self.hidden = False

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.in_title = True
        if tag == "main":
            self.in_main = True
        if tag in {"script", "style"}:
            self.hidden = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "main":
            self.in_main = False
        if tag in {"script", "style"}:
            self.hidden = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_main and not self.hidden:
            self.body.append(data)


root = Path(sys.argv[1])
entries = []
for path in sorted(root.rglob("*.html")):
    url = path.relative_to(root).as_posix()
    if path.name == "index.html":
        url = url.removesuffix("index.html")
    if url in {"search/", "404.html"}:
        continue
    page = Page()
    page.feed(path.read_text(encoding="utf-8"))
    body = " ".join(" ".join(page.body).split())
    if page.title.strip() and body:
        entries.append({"url": url, "title": page.title.strip(), "text": body})
if not entries:
    raise SystemExit("No pages found for the search index")
(root / "search-index.json").write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")
