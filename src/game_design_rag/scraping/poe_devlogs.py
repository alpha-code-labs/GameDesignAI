import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "path_of_exile" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated PoE design/dev articles & diaries
DEVLOG_URLS = [
    # Official / forum dev diaries & vision
    "https://www.pathofexile.com/forum/view-thread/91628",  # Dev diary archive / GGG vision
    "https://www.pathofexile.com/forum/view-thread/398",    # Early dev diary about balance tools

    # Making-of & studio story
    "https://www.pcgamer.com/the-making-of-path-of-exile/",

    # Economy & systems design
    "https://www.gamedeveloper.com/design/path-of-exile-economy-currency-trading",
    "https://seanprobably.medium.com/how-path-of-exile-revolutionizes-gaming-economy-8c97523cb907",

    # Design philosophy / systemic analysis
    "https://www.reddit.com/r/pathofexile/comments/qe94my/a_short_essay_about_systems_and_ideology_in_path/",
    "https://blog.novadrift.io/path-of-exile-influence/",
    "https://www.gamesradar.com/games/when-i-was-growing-up-games-were-designed-to-be-fun-not-manipulative-path-of-exile-co-creator-shines-a-blacklight-on-the-bulls-t-design-tricks-infesting-all-my-live-service-games/",
    "https://ejournals.eu/czasopismo/przeglad-kulturoznawczy/artykul/tedious-by-design-institutionalized-labor-of-content-creators-in-the-game-as-a-service-model-the-path-of-exile-case-study/",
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


def scrape_poe_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Path of Exile...")
    for url in tqdm(DEVLOG_URLS, desc="PoE devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All PoE devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_poe_devlogs()
