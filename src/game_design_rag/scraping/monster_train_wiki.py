import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

# Project root
BASE_DIR = Path(__file__).resolve().parents[3]

RAW_WIKI_DIR = BASE_DIR / "data" / "raw" / "monster_train" / "wiki"
RAW_WIKI_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Key Monster Train wiki pages (surface-level pass)
WIKI_PAGES = {
    "main_page": "https://monster-train.fandom.com/wiki/Monster_Train_Wiki",
    "game_page": "https://monster-train.fandom.com/wiki/Monster_Train",
    "clans": "https://monster-train.fandom.com/wiki/Clans",
    "units": "https://monster-train.fandom.com/wiki/Units",
    "cards": "https://monster-train.fandom.com/wiki/Cards",
    "artifacts": "https://monster-train.fandom.com/wiki/Artifacts",
    "enemies": "https://monster-train.fandom.com/wiki/Enemies",
    "mechanics": "https://monster-train.fandom.com/wiki/Mechanics",
    "status_effects": "https://monster-train.fandom.com/wiki/Status_Effects",
    "upgrades": "https://monster-train.fandom.com/wiki/Upgrades",
}


def fetch_page(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=20)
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

    text = main.get_text(separator="\n", strip=True)
    return text


def save_quick_text(slug: str, text: str) -> Path:
    txt_path = RAW_WIKI_DIR / f"{slug}.txt"
    txt_path.write_text(text, encoding="utf-8")
    return txt_path


def scrape_monster_train_wiki(pause_seconds: float = 2.0) -> None:
    print(f"Saving raw Monster Train wiki pages into: {RAW_WIKI_DIR}")

    for slug, url in tqdm(WIKI_PAGES.items(), desc="Scraping Monster Train wiki"):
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
    scrape_monster_train_wiki()
