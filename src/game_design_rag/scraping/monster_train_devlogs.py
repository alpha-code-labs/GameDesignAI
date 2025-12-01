import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "monster_train" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Monster Train design / analysis / review essays
DEVLOG_URLS = [
    # Deep design/geometry analysis
    "https://medium.com/@gwenckatz/going-rogue-monster-train-de73fde50fea",
    # Big feature piece on design & comparison to StS
    "https://www.pcgamer.com/monster-train-is-a-deckbuilder-that-tries-to-do-it-all-and-actually-pulls-it-off/",
    # Roguelike deckbuilder design discussion incl. Monster Train
    "https://nerdlab-games.com/061-fun-and-frustration-in-roguelike-deckbuilding-games-like-monster-train-and-slay-the-spire/",
    # Sons of the Spire – focuses on Monster Train
    "https://www.celjaded.com/sons-of-the-spire-monster-train/",
    # Longer design-focused reviews
    "https://boilingsteam.com/monster-train-review/",
    "https://juvenileowl.com/monster-train-review",
    "https://midlifegamergeek.com/2023/04/11/video-game-review-monster-train-steam-deck/",
    "https://www.sketchingdetails.com/monstertrainreview/",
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


def scrape_monster_train_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Monster Train...")
    for url in tqdm(DEVLOG_URLS, desc="Monster Train devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Monster Train devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_monster_train_devlogs()
