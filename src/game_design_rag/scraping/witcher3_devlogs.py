import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "witcher_3" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Witcher 3 design/dev analysis URLs
DEVLOG_URLS = [
    # GameDeveloper (ex-Gamasutra) design analyses
    "https://www.gamedeveloper.com/design/design-lessons-from-the-witcher-3",                    # design lessons 
    "https://www.gamedeveloper.com/design/opinion-breaking-down-the-success-of-i-the-witcher-3-i-s-open-world",  # open world analysis 
    "https://www.gamedeveloper.com/design/level-design-analysis-oxenfurt-level-in-the-witcher-3-wild-hunt",      # Oxenfurt level analysis 

    # Quest / narrative design
    "https://medium.com/game-writing-guide/link-how-to-structure-a-quest-like-the-witcher-3-af65b951de26",       # quest structure 
    "https://www.pcgamer.com/how-the-witcher-3s-best-quest-was-made/",                                            # Bloody Baron quest 
    "https://thegameevolution.wordpress.com/2015/08/15/the-witcher-3-narratives-of-importance-and-the-challenges-of-story-telling/",  # narrative design 

    # UX / world / systems analysis
    "https://flavio-lee.medium.com/toss-a-coin-to-your-witcher-ux-447aed6bb318",                                  # UX perspective 
    "https://www.gamedeveloper.com/design/the-best-design-talks-of-gdc",                                          # includes quest design lessons section 
    "https://howthewitcher3sdevelopersensuredtheiropenworld.kotaku.com".replace("howthewitcher3sdevelopersensuredtheiropenworld", "how-the-witcher-3s-developers-ensured-their-open-world-1735034176"),  # world design 

    # Meta / pipeline / feature design
    "https://gameasart.com/blog/2016/03/25/gdc-how-the-witcher-devs-turn-great-ideas-into-game-features/",        # turning ideas into features 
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


def scrape_witcher3_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for The Witcher 3...")
    for url in tqdm(DEVLOG_URLS, desc="Witcher 3 Devlogs/Design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Witcher 3 devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_witcher3_devlogs()
