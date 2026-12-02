"""Audit generated local paths, fragments, duplicate IDs and image descriptions."""
from html.parser import HTMLParser
from pathlib import Path
import os
from urllib.parse import unquote, urlsplit

DIST = Path(os.environ.get("RIVER_OUTPUT_DIR", Path(__file__).resolve().parent / "dist")).resolve()


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.images = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        key = attrs.get("id")
        if key:
            if key in self.ids:
                self.errors.append(f"Repeated id {key}")
            self.ids.add(key)
        for name in ("src", "href"):
            if attrs.get(name):
                self.links.append(attrs[name])
        if tag == "img":
            if "data-editorial-plate" not in attrs:
                self.images.append(attrs.get("src", ""))
            if not attrs.get("alt", "").strip():
                self.errors.append("Image needs a description")


def audit():
    docs = {}
    for path in DIST.rglob("*.html"):
        if path.parent.name == "downloads":
            continue
        doc = Document()
        doc.feed(path.read_text())
        docs[path] = doc
    checks = 0
    errors = []
    all_photos = set()
    for path, doc in docs.items():
        errors.extend(f"{path.name}: {error}" for error in doc.errors)
        page_photos = set()
        for image in doc.images:
            asset = (path.parent / image).resolve()
            if asset.parent != DIST / "images":
                continue
            key = asset.stem.removeprefix("thumb-")
            if key in page_photos:
                errors.append(f"Repeated photograph {key} on {path.relative_to(DIST)}")
            page_photos.add(key)
        all_photos.update(page_photos)
        route = path.relative_to(DIST)
        if route.parts[0] == "photos" and page_photos != {route.parent.name}:
            errors.append(f"{route}: expected the matching photograph")
        if route.as_posix() == "photo-journal/index.html":
            expected = {item.removeprefix("photo-") for item in doc.ids if item.startswith("photo-")}
            if page_photos != expected:
                errors.append(f"{route}: collection items and displayed photographs differ")
        for link in doc.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            dest = (path.parent / unquote(url.path)).resolve() if url.path else path
            if dest.is_dir():
                dest = dest / "index.html"
            checks += 1
            if not dest.exists() or (url.fragment and dest in docs and unquote(url.fragment) not in docs[dest].ids):
                errors.append(f"{path.relative_to(DIST)} -> {link}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Verified {checks} local references across {len(docs)} pages and {len(all_photos)} unique photographs.")


if __name__ == "__main__":
    audit()
