import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_WIKI_DIR = BASE_DIR / "data" / "raw" / "elden_ring" / "wiki"
RAW_WIKI_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Core Elden Ring hub pages (Wikipedia + Fextralife)
WIKI_PAGES = {
    "main_page": "https://en.wikipedia.org/wiki/Elden_Ring",
    "game_page": "https://eldenring.wiki.fextralife.com/Elden+Ring+Wiki",
    "walkthrough": "https://eldenring.wiki.fextralife.com/Walkthrough",
    "weapons": "https://eldenring.wiki.fextralife.com/Weapons",
    "bosses": "https://eldenring.wiki.fextralife.com/Bosses",
    "classes": "https://eldenring.wiki.fextralife.com/Classes",
    "ashes_of_war": "https://eldenring.wiki.fextralife.com/Ashes+of+War",
}


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_raw_html(slug: str, html: str) -> Path:
    path = RAW_WIKI_DIR / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return path


def quick_clean_to_text(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    # Try common main-content containers (Wikipedia + Fextralife)
    candidates = [
        soup.find("main"),
        soup.find("article"),
        soup.find("div", {"id": "wiki-content-block"}),
        soup.find("div", {"id": "wiki-content"}),
        soup.find("div", {"id": "content"}),
        soup.find("div", {"class": "mw-parser-output"}),
    ]
    main = next((c for c in candidates if c), soup)

    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def save_quick_text(slug: str, text: str) -> Path:
    path = RAW_WIKI_DIR / f"{slug}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def scrape_elden_ring_wiki(pause_seconds: float = 2.0) -> None:
    print(f"📌 Saving raw Elden Ring wiki pages into: {RAW_WIKI_DIR}")

    for slug, url in tqdm(WIKI_PAGES.items(), desc="Scraping Elden Ring wiki"):
        try:
            html = fetch(url)
            html_path = save_raw_html(slug, html)
            text = quick_clean_to_text(html)
            txt_path = save_quick_text(slug, text)

            print(f"\n✅ Saved '{slug}':")
            print(f"   HTML → {html_path}")
            print(f"   Text → {txt_path}")

            time.sleep(pause_seconds)
        except Exception as e:
            print(f"\n❌ Error fetching {slug} ({url}): {e}")

    print(f"\n✅ Finished scraping Elden Ring wiki hub pages → {RAW_WIKI_DIR}")


if __name__ == "__main__":
    scrape_elden_ring_wiki()
