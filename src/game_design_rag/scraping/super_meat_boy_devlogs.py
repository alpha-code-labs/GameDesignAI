import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "super_meat_boy" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated devlogs / deep design analyses about Super Meat Boy
DEVLOG_URLS = [
    # Official / semi-official dev & postmortem
    "https://www.gamedeveloper.com/audio/postmortem-team-meat-s-i-super-meat-boy-i-",
    "https://www.gamedeveloper.com/game-platforms/-i-super-meat-boy-i-s-mcmillen-explains-why-so-hard-",
    "https://www.gamedeveloper.com/design/making-meat-boy-move",

    # Deep design / level design analysis
    "https://critical-gaming.squarespace.com/blog/2011/1/5/super-meat-boy-pt1.html",
    "https://critical-gaming.squarespace.com/blog/2011/1/7/super-meat-boy-pt4.html",
    "https://medium.com/%40jaredrusso/level-design-hall-of-fame-super-meat-boy-d3c5a3332cc6",
    "https://gamificationplus.uk/how-games-work-super-meat-boy/",
    "https://etao.blog/2010/11/06/smb/",
    "https://doublejumpgamingnews.com/Articles/super-meatboy.html",
    "https://secondtruth.com/2011/07/13/very-fast-made-of-meat/",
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


def scrape_super_meat_boy_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Super Meat Boy...")
    for url in tqdm(DEVLOG_URLS, desc="Super Meat Boy devlogs"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Super Meat Boy devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_super_meat_boy_devlogs()
