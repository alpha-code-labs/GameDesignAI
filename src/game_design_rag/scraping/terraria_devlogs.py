import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "terraria" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

DEVLOG_URLS = [
    # Balance / class / progression analysis
    "https://www.greenyneko.com/2018/05/balancing-in-terraria-part-1.html",
    "https://www.greenyneko.com/2018/05/balancing-in-terraria-is-state-part-2.html",
    # General game-design analysis
    "https://tomsgamedesignportfolio.wordpress.com/2019/02/26/game-analysis/",
    "https://www.willwight.com/a-blog-of-dubious-intent/terraria-and-progression-fantasy",
    "https://ggservers.com/blog/a-complete-review-of-terraira/",
    "https://ggservers.com/blog/the-entire-lore-of-terraria/",
    "https://jayisgames.com/review/terraria.php",
]


def slugify(url: str) -> str:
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


def scrape_terraria_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} Terraria devlogs/design posts...")
    for url in tqdm(DEVLOG_URLS, desc="Terraria Devlogs/Design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Terraria devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_terraria_devlogs()
