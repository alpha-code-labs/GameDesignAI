import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "dark_souls" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Dark Souls design / dev / analysis articles
DEVLOG_URLS = [
    # Core game design & narrative
    "https://www.gamedeveloper.com/design/dark-souls-game-design-analysis-why-do-we-come-back-to-die-",
    "https://www.gamedeveloper.com/design/on-the-design-of-dark-souls",
    "https://www.gamedeveloper.com/design/narrative-design-in-dark-souls",

    # Level design / Undead Burg / world structure
    "https://slickaria.blog/2020/09/30/analysis-random-design-tidbits-from-a-dark-souls-level-undead-burg/",
    "https://karamablog.xyz/making-sense-of-dark-souls-undead-level-design/",
    "https://book.leveldesignbook.com/studies/sp/undead-burg",

    # Difficulty / challenge philosophy / design lessons
    "https://sites.create.ou.edu/gamedev/2023/11/07/why-dark-souls-difficulty-is-perfect-a-kind-of-review/",
    "https://game-wisdom.com/critical/designers-learn-dark-souls",
    "https://gamesnight.nz/the-philosophy-of-challenge-what-modern-games-forgot-after-dark-souls/",

    # Deeper thematic/design reflection
    "https://loaphmeat.wordpress.com/2018/02/06/overthinking-good-game-design-and-dark-souls/",
    "https://thegemsbok.com/art-reviews-and-articles/dark-souls-from-software-existentialism-philosophy/",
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


def scrape_dark_souls_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Dark Souls...")
    for url in tqdm(DEVLOG_URLS, desc="Dark Souls devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Dark Souls devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_dark_souls_devlogs()
