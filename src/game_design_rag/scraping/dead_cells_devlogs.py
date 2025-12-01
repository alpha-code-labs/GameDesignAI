import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "dead_cells" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Dead Cells design / dev / analysis articles
DEVLOG_URLS = [
    # Official / deep dives / level design
    "https://deepnight.net/tutorial/the-level-design-of-dead-cells-a-hybrid-approach/",
    "https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-",
    "https://matthal.medium.com/the-hook-line-and-sinker-of-dead-cells-why-its-so-hard-to-put-down-1fb5d3ac54db",
    "https://steemit.com/gaming/%40tessierq/level-design-analysis-dead-cells",
    "https://www.kokutech.com/blog/gamedev/design-patterns/flow-state/dead-cells",
    "https://mcvuk.com/development-news/when-we-made-dead-cells/",

    # Reviews / design-focused commentary
    "https://critpoints.net/2020/04/30/dead-cells-review/",
    "https://www.hrkgame.com/newsroom/dead-cells-demystified-a-detailed-game-review/",

    # Accessibility / assist mode design
    "https://www.gamedeveloper.com/design/dead-cells-devs-drop-surprise-accessibility-update",
    "https://www.nintendolife.com/news/2022/06/dead-cells-accessibility-focused-update-adds-assist-mode-difficulty-options-and-more",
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


def scrape_dead_cells_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Dead Cells...")
    for url in tqdm(DEVLOG_URLS, desc="Dead Cells devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Dead Cells devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_dead_cells_devlogs()
