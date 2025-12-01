import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "devil_may_cry_5" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated DMC5 design / analysis / review articles
DEVLOG_URLS = [
    "https://www.dualshockers.com/devil-may-cry-5-accessible-to-newcomers/",
    "https://fextralife.com/devil-may-cry-5-review-ssstylish-perfection/",
    "https://www.ramblingaboutgames.com/blog/dmc5",
    "https://stevivor.com/reviews/devil-may-cry-5-review-excellent-combat-dated-design/",
    "https://passionforgamessite.wordpress.com/2020/11/29/devil-may-cry-5s-cathartic-purity/",
    "https://www.theguardian.com/games/2019/mar/06/devil-may-cry-5-review-a-triumphant-return-to-stylish-demon-slaughter",
    "https://www.dsogaming.com/special/reviews/devil-may-cry-5-review-so-stylish-very-thrilling-too-dull/",
    "https://www.gq.com/story/review-devil-may-cry-5-kicks-it-old-school-like-ice-t",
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


def scrape_dmc5_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Devil May Cry 5...")
    for url in tqdm(DEVLOG_URLS, desc="DMC5 devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Devil May Cry 5 devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_dmc5_devlogs()
