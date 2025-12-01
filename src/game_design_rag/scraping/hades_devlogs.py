import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "hades" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Hades design / analysis / dev-style articles
DEVLOG_URLS = [
    # GameDeveloper – narrative / structure
    "https://www.gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death",

    # Medium – storytelling + narrative analysis
    "https://medium.com/@amaraeden/the-storytelling-genius-of-hades-5bed3d7c2609",
    "https://medium.com/@jordanjohnswork/gameplay-mechanics-and-overall-design-of-hades-06f7fe73f211",
    "https://medium.com/@natalia-nazeem/failure-is-death-and-death-is-progress-the-use-of-repetition-replayability-and-narrative-673cfa4e2e8",

    # Case study / design-focused blogs
    "https://www.davideaversa.it/blog/hades-case-study-storytelling-roguelike-games/",
    "https://indie-hive.com/hades/",
    "https://cogconnected.com/feature/what-makes-hades-so-special/",
    "https://tech4gamers.com/game-dev-students-should-analyze-hades-for-design-lessons/",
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


def scrape_hades_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Hades...")

    for url in tqdm(DEVLOG_URLS, desc="Hades devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Hades devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_hades_devlogs()
