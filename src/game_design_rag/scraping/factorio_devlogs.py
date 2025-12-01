import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "factorio" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Factorio design / dev / analysis / systems posts
DEVLOG_URLS = [
    # Official-style / postmortem / design diaries / systems discussion
    "https://factorio.com/blog/post/fff-1",
    "https://factorio.com/blog/post/fff-100",
    "https://factorio.com/blog/post/fff-200",
    "https://factorio.com/blog/post/fff-300",
    "https://factorio.com/blog/post/fff-350",
    "https://factorio.com/blog/post/fff-360",

    # External analysis / design breakdowns
    "https://www.gamedeveloper.com/design/the-incredible-design-of-factorio",
    "https://keithburgun.net/factorio-and-the-joy-of-optimization/",
    "https://www.gamasutra.com/view/news/305679/Building_Factorio_how_a_hobby_game_became_a_steam_sensation.php",
    "https://www.pcgamer.com/the-making-of-factorio/",
]


def slugify(url: str) -> str:
    """Turn a URL into a safe filename slug."""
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


def scrape_factorio_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Factorio...")

    for url in tqdm(DEVLOG_URLS, desc="Factorio devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Factorio devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_factorio_devlogs()
