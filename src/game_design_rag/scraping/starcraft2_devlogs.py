import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "starcraft_2" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

DEVLOG_URLS = [
    # Blizzard dev / direction posts
    "https://news.blizzard.com/en-us/article/4833874/developer-update-heart-of-the-swarm-multiplayer",
    "https://news.blizzard.com/en-us/article/23544726/starcraft-ii-update-october-15-2020",
    "https://news.blizzard.com/en-us/article/24225313/starcraft-ii-5-0-15-patch-notes",

    # Design / postmortem style articles
    "https://www.gamedeveloper.com/business/the-design-of-i-starcraft-ii-i-",
    "https://www.gamedeveloper.com/design/the-game-design-of-starcraft-ii-designing-an-e-sport",
    "https://medium.com/%40GWBycer/does-starcrafts-2-design-still-succeed-d44c7c96fc71",
    "https://www.superjumpmagazine.com/is-starcraft-2s-strategy-design-still-a-winning-formula/",
    "https://mattschuler.wordpress.com/2010/08/15/starcraft-2-beta-secures-rts-supremacy/",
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


def scrape_starcraft2_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for StarCraft 2...")
    for url in tqdm(DEVLOG_URLS, desc="SC2 Devlogs/Design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All SC2 devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_starcraft2_devlogs()
