import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "ori" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Ori devlogs / design / postmortems / art & animation pieces
DEVLOG_URLS = [
    # Blind Forest postmortem / dev
    "https://www.gamedeveloper.com/audio/postmortem-moon-studios-heartfelt-i-ori-and-the-blind-forest-i-",
    "https://www.voxgroovy.is/archives/11788",  # Art behind Ori and the Blind Forest

    # Will of the Wisps narrative / critique / mechanics
    "https://www.gamedeveloper.com/design/ori-and-the-will-of-the-wisps-destroying-hope",
    "https://summergbaker.blog/2022/07/14/ori-and-the-will-of-the-wisps-gameplay-mechanics-why-i-quit-and-why-i-came-back-game-review/",

    # Series / development / tech context
    "https://lorgoncewas.medium.com/ori-and-the-series-development-9a6606656805",

    # Animation / GDC notes etc.
    "https://zyzyz.github.io/en/2018/01/GDC2015-Animating-Ori/",
    "https://thetodaywriter.wordpress.com/2015/03/13/ori-and-the-blind-forest-gorgeous-graphics-and-complex-gameplay-moon-studios-knocks-it-out-of-the-park/",
    "https://joelchrono.xyz/blog/ori-and-the-blind-forest/",
]


def slugify(url: str) -> str:
    """Turn a URL into a filesystem-safe slug."""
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


def scrape_ori_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Ori...")
    for url in tqdm(DEVLOG_URLS, desc="Ori devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Ori devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_ori_devlogs()
