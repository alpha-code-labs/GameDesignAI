import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

# Project root (same pattern as other games)
BASE_DIR = Path(__file__).resolve().parents[3]

RAW_WIKI_DIR = BASE_DIR / "data" / "raw" / "path_of_exile" / "wiki"
RAW_WIKI_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Core PoE wiki pages for a surface pass
WIKI_PAGES = {
    "main_page": "https://www.poewiki.net/wiki/Path_of_Exile",              # game overview 
    "game_mechanics": "https://www.poewiki.net/wiki/Game_mechanics",        # key mechanics hub 
    "game_mechanics_category": "https://www.poewiki.net/wiki/Category:Game_mechanics",  # category listing 
    "skill_gem": "https://www.poewiki.net/wiki/Skill_gem",                  # skill gem system 
    "gem": "https://www.poewiki.net/wiki/Gem",                              # gem types / transfigured gems 
    "league_mechanics": "https://www.poewiki.net/wiki/League_mechanics",    # league mechanics hub 
    "atlas_passive_tree": "https://www.poewiki.net/wiki/Atlas_Passive_Skill_Tree",  # atlas passive tree 
    "boss_monsters_category": "https://www.poewiki.net/wiki/Category:Boss_monsters",  # boss category hub 
}


def fetch_page(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_raw_html(slug: str, html: str) -> Path:
    filename = RAW_WIKI_DIR / f"{slug}.html"
    filename.write_text(html, encoding="utf-8")
    return filename


def quick_clean_to_text(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    main = (
        soup.find("div", {"class": "mw-parser-output"})
        or soup.find("div", {"id": "content"})
        or soup
    )

    # crude text extraction just for inspection / sanity
    text = main.get_text(separator="\n", strip=True)
    return text


def save_quick_text(slug: str, text: str) -> Path:
    txt_path = RAW_WIKI_DIR / f"{slug}.txt"
    txt_path.write_text(text, encoding="utf-8")
    return txt_path


def scrape_path_of_exile_wiki(pause_seconds: float = 2.0) -> None:
    print(f"Saving raw Path of Exile wiki pages into: {RAW_WIKI_DIR}")

    for slug, url in tqdm(WIKI_PAGES.items(), desc="Scraping PoE wiki"):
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
    scrape_path_of_exile_wiki()
