import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "slay_the_spire" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Slay the Spire design / dev articles
DEVLOG_URLS = [
    # Design, progression, “loser-friendly” concepts
    "https://cjleo.com/blog/on-slay-the-spire-and-making-games-more-loser-friendly/",
    "https://www.cloudfallstudios.com/blog/2020/11/2/game-design-tips-reverse-engineering-slay-the-spires-decisions",
    "https://artent.net/2020/10/11/analyzing-slay-the-spire-and-sharing-the-analysis/",
    "https://www.anuflora.com/game/?p=4459",
    "https://medium.com/@steamcakelord/iat-210-slay-the-spire-an-analysis-of-the-art-of-deck-building-rogue-lite-game-7d1c6e289525",

    # Data-driven balancing / dev perspective
    "https://www.gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder",
    "https://justingarydesign.substack.com/p/casey-yano-designing-with-detail",
    "https://justingarydesign.substack.com/p/anthony-giovannetti-crafting-slay",

    # Architecture / content-as-code (from a dev)
    "https://caseyyano.com/on-evaluating-godot-b35ea86e8cf4",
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


def scrape_slay_the_spire_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Slay the Spire...")
    for url in tqdm(DEVLOG_URLS, desc="StS devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Slay the Spire devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_slay_the_spire_devlogs()
