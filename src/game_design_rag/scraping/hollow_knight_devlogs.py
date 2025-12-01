import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "hollow_knight" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

DEVLOG_URLS = [
    # Official / semi-official / dev-side
    "https://www.teamcherry.com.au/blog/introducing-hollow-knight",
    "https://www.gamedeveloper.com/design/how-the-i-hollow-knight-i-devs-mapped-out-their-metroidvania-",
    "https://www.gamedeveloper.com/design/the-surreal-philosophy-of-hollow-knight",
    "https://app2top.com/game_development_diaries",  # contains "How Hollow Knight was created"

    # Deep design analyses / essays
    "https://dimasgibi.medium.com/hollow-knight-a-lesson-in-game-design-8cc4ff8aa1cd",
    "https://medium.com/%40balloonmonsoon/what-hollow-knights-creators-can-teach-you-about-creativity-753bc71e32d1",
    "https://ushallplay.wordpress.com/2022/10/02/charm-system-in-hollow-knight/",
    "https://www.behance.net/gallery/79996085/Analysis-Progression-and-Level-Design-of-Hollow-Knight",
    "https://blog.uat.edu/art-analysis-hollow-knight",
    "https://champicky.com/2022/03/23/hollow-knight-interface-design-analysis/",
]


def slugify(url: str) -> str:
    """
    Turn a URL into a safe filename slug.
    """
    # take last non-empty part of path or whole hostname+path
    path = url.split("://", 1)[-1]
    path = path.rstrip("/")

    # replace non-alphanumeric with _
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


def scrape_hollow_knight_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Hollow Knight...")
    for url in tqdm(DEVLOG_URLS, desc="Devlogs/Design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_hollow_knight_devlogs()
