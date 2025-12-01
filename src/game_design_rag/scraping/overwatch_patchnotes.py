import time
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parents[3]

OUT_DIR = BASE_DIR / "data" / "raw" / "overwatch" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Overwatch 2 patch notes hub + a few representative patch-note pages.
PATCH_NOTE_URLS = [
    # Hub / index
    "https://overwatch.blizzard.com/en-us/news/patch-notes/",
    # Example specific patch pages (surface-level; good enough for now)
    "https://overwatch.blizzard.com/en-us/news/patch-notes/overwatch-2-retaliation/",
    "https://overwatch.blizzard.com/en-us/news/patch-notes/overwatch-2-season-11-midseason-patch-notes/",
    "https://overwatch.blizzard.com/en-us/news/patch-notes/overwatch-2-season-11-patch-notes/",
]


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def slugify_url(url: str) -> str:
    # simple slug: last non-empty path part, fallback to whole host+path
    path = url.split("://", 1)[-1].rstrip("/")
    slug = path.replace("/", "_")
    return slug.lower()


def save_html(slug: str, html: str) -> Path:
    path = OUT_DIR / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return path


def scrape_overwatch_patch_notes():
    print(f"📌 Scraping {len(PATCH_NOTE_URLS)} Overwatch patch-note pages...")
    for url in PATCH_NOTE_URLS:
        slug = slugify_url(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ Overwatch patch notes saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_overwatch_patch_notes()
