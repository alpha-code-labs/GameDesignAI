import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "destiny_2" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Destiny 2 design / dev / analysis / systems articles
DEVLOG_URLS = [
    # Dungeon / encounter / level design
    "https://blacknerdproblems.com/dissecting-the-design-of-destiny-2s-duality-dungeon/",
    "https://joshmckenna574.wordpress.com/2020/08/10/d2-design-analysis-the-light-dark-of-prophecy/",
    "https://medium.com/@redzombie18/destiny-2-hand-holding-with-the-eyes-77969e9d9ad9",

    # Systems, loot, live-service structure
    "https://docseuss.medium.com/lets-talk-about-destiny-2-s-loot-system-deafeab39f97",
    "https://www.gamedeveloper.com/business/destiny-2----what-might-have-been",
    "https://gamers-haven.org/articles/destiny-2-and-the-chore-model-how-bungie-lost-player-trust/",

    # Expansion / challenge / campaign design
    "https://joshmckenna574.wordpress.com/2023/06/28/destiny-2-the-witch-queen-review/",
    "https://www.polygon.com/2017/9/5/16230016/destiny-2-review/",
    "https://gamesanalyzed.weebly.com/home/destiny-2-forsaken-loss-of-life-and-mind-character-and-game-design-analysis",

    # Accessibility & difficulty discussion
    "https://caniplaythat.com/2023/04/19/bungie-revamps-accessibility-in-destiny-2/",
    "https://geekygimp.com/accessibility-in-destiny-2-a-deaf-gamers-perspective/",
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


def scrape_destiny2_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Destiny 2...")
    for url in tqdm(DEVLOG_URLS, desc="Destiny 2 devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Destiny 2 devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_destiny2_devlogs()
