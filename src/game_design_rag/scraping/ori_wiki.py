import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_WIKI_DIR = BASE_DIR / "data" / "raw" / "ori" / "wiki"
RAW_WIKI_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Key Ori (Blind Forest) wiki pages on Fandom
WIKI_PAGES = {
    "main_page": "https://oriandtheblindforest.fandom.com/wiki/Ori_and_the_Blind_Forest_Wiki",
    "game_page": "https://oriandtheblindforest.fandom.com/wiki/Ori_and_the_Blind_Forest",
    "ori_character": "https://oriandtheblindforest.fandom.com/wiki/Ori",
    "abilities": "https://oriandtheblindforest.fandom.com/wiki/Abilities",
    "skills": "https://oriandtheblindforest.fandom.com/wiki/Skills",
    "areas_category": "https://oriandtheblindforest.fandom.com/wiki/Category:Locations",
    "enemies_category": "https://oriandtheblindforest.fandom.com/wiki/Category:Enemies",
    "collectibles": "https://oriandtheblindforest.fandom.com/wiki/Collectibles",
}


def fetch_page(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    return resp.text


def save_raw_html(slug: str, html: str) -> Path:
    path = RAW_WIKI_DIR / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return path


def quick_clean_to_text(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    main = (
        soup.find("div", {"class": "mw-parser-output"})
        or soup.find("div", {"class": "page__main"})
        or soup
    )

    # Basic junk removal
    for tag in main.find_all(["script", "style", "noscript"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def save_quick_text(slug: str, text: str) -> Path:
    path = RAW_WIKI_DIR / f"{slug}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def scrape_ori_wiki(pause_seconds: float = 2.0) -> None:
    print(f"Saving raw Ori wiki pages into: {RAW_WIKI_DIR}")

    for slug, url in tqdm(WIKI_PAGES.items(), desc="Scraping Ori wiki"):
        try:
            html = fetch_page(url)
            html_path = save_raw_html(slug, html)
            text = quick_clean_to_text(html)
            txt_path = save_quick_text(slug, text)

            print(f"\n✅ Saved '{slug}':")
            print(f"   HTML → {html_path}")
            print(f"   Text → {txt_path}")

            time.sleep(pause_seconds)
        except Exception as e:
            print(f"\n❌ Error fetching {slug} ({url}): {e}")


if __name__ == "__main__":
    scrape_ori_wiki()
