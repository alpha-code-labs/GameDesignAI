import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "hearthstone" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Hearthstone design / analysis / meta articles
DEVLOG_URLS = [
    # Design & meta analysis
    "https://www.polygon.com/2014/3/21/5532790/hearthstone-design-interview",
    "https://www.pcgamer.com/how-hearthstone-was-designed-to-be-understood-in-seconds/",
    "https://www.destructoid.com/how-blizzard-designed-hearthstones-hero-powers/",
    "https://medium.com/@mpalmerlee/what-hearthstone-can-teach-us-about-game-design-3b1d6f9f3b27",
    "https://game-wisdom.com/critical/hearthstone-card-design",

    # Progression / economy / free-to-play
    "https://www.gamasutra.com/view/news/237296/A_look_at_Hearthstones_free_to_play_design.php",
    "https://www.thegamedesignforum.com/features/hearthstone01.html",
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


def scrape_hearthstone_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Hearthstone...")

    for url in tqdm(DEVLOG_URLS, desc="Hearthstone devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Hearthstone devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_hearthstone_devlogs()
