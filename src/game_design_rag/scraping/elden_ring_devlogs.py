import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "elden_ring" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Elden Ring design / analysis / UX / narrative articles
DEVLOG_URLS = [
    "https://game-wisdom.com/critical/elden-ring-ignores-20-years-open-world-design",
    "https://thegemsbok.com/art-reviews-and-articles/elden-ring-fromsoftware-critique-mechanics-analysis/",
    "https://www.gamedeveloper.com/game-platforms/narrative-design-in-elden-ring",
    "https://jjrivera.com/ux-design-of-elden-ring/",
    "https://doshmanziari.substack.com/p/the-best-of-elden-rings-level-design",
    "https://theguardian.com/games/article/2024/jun/26/pushing-buttons-meeting-hidetaka-miyazaki",
    "https://medium.com/@nesterenkodmitry96/frame-by-frame-elden-ring-vs-ac-valhalla-dash-and-enemy-attacks-7ff7138b718e",
    "https://startmenu.co.uk/home/elden-ring-not-masterpiece-winter-spectacular",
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


def scrape_elden_ring_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Elden Ring...")

    for url in tqdm(DEVLOG_URLS, desc="Elden Ring devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Elden Ring devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_elden_ring_devlogs()
