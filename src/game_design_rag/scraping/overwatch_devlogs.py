import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "overwatch" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Overwatch devlogs / design / analysis articles
DEVLOG_URLS = [
    # Official Blizzard developer blogs
    "https://overwatch.blizzard.com/en-us/news/23816408/overwatch-2-developer-blog-designing-heroes-for-a-new-era/",
    "https://overwatch.blizzard.com/en-gb/news/23629160/behind-the-scenes-of-overwatch-2-s-development/",
    "https://overwatch.blizzard.com/en-us/news/23896785/overwatch-2-developer-blog-matchmaker-and-competitive-deep-dive-part-1/",

    # Dev / production process
    "https://www.gamedeveloper.com/business/pulling-back-the-curtain-on-i-overwatch-s-i-development-process",

    # Visual / technical style
    "https://80.lv/articles/overwatch-technical-overview",
    "https://www.akendi.com/blog/overwatch-review-a-masterpiece-in-ux-design/",

    # Level design analyses
    "https://medium.com/%40rosiiheart/overwatch-level-design-case-study-41a14cd9baf6",
    "https://slgamedesign.wordpress.com/2020/04/23/level-design-in-overwatch/",
]


def slugify(url: str) -> str:
    """
    Turn a URL into a safe filename slug.
    """
    path = url.split("://", 1)[-1]
    path = path.rstrip("/")
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", path)
    return slug.strip("_").lower()


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_html(slug: str, html: str) -> Path:
    path = OUT_DIR / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return path


def scrape_overwatch_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Overwatch...")
    for url in tqdm(DEVLOG_URLS, desc="Overwatch devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Overwatch devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_overwatch_devlogs()
