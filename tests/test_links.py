"""Each link and picture within the site leads to a file, and each #part to an element of its page."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

DOCS = Path(__file__).parents[1] / "docs"
SITE = "https://kingsmint.org/"


class Page(HTMLParser):
    def __init__(self, text: str):
        super().__init__()
        self.ids, self.links = set(), []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.ids.add(attrs.get("id"))
        self.links += [attrs[name] for name in ("href", "src", "poster") if attrs.get(name)]
        if (attrs.get("content") or "").startswith(SITE):
            self.links.append(attrs["content"])


def test_links():
    pages = {path: Page(path.read_text("utf-8")) for path in DOCS.rglob("*.html")}
    assert pages
    broken = []
    for path, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if link.startswith(SITE):
                target = DOCS / unquote(url.path).lstrip("/")
            elif url.scheme or url.netloc:
                continue
            else:
                target = path.parent / unquote(url.path) if url.path else path
            target = target.resolve()
            if target.is_dir():
                target /= "index.html"
            missing = url.fragment and target in pages and url.fragment not in pages[target].ids
            if not target.is_file() or missing:
                broken.append(f"{path.relative_to(DOCS)}: {link}")
    assert not broken, "\n".join(broken)
