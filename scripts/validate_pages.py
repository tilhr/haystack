"""Validate the published static pages without external dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "privacy.html", "terms.html")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = 0
        self.h1 = 0
        self.links = []
        self.lang = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        elif tag == "title":
            self.title += 1
        elif tag == "h1":
            self.h1 += 1
        elif tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])


def validate():
    errors = []
    for name in PAGES:
        path = ROOT / name
        if not path.is_file():
            errors.append(f"{name}: missing page")
            continue
        page = Page()
        page.feed(path.read_text(encoding="utf-8-sig"))
        page.close()
        if page.title != 1 or page.h1 != 1 or not page.lang:
            errors.append(f"{name}: expected one title, one h1 and a language")
        for href in page.links:
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (path.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.is_file():
                errors.append(f"{name}: invalid local link {href}")
        expected = {"terms.html", "privacy.html"} if name == "index.html" else {"index.html"}
        if not expected.issubset(page.links):
            errors.append(f"{name}: missing required navigation")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(PAGES)} public HTML pages.")


if __name__ == "__main__":
    validate()
