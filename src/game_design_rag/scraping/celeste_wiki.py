import os
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

# Project root (same pattern as Hollow Knight script)
BASE_DIR = Path(__file__).resolve().parents[3]

RAW_WIKI_DIR = BASE_DIR / "data" / "raw" / "celeste" / "wiki"
RAW_WIKI_DIR.mkdir(parents=True, exist_ok=True)

# Key Celeste wiki hub pages
WIKI_PAGES = {
    "main_page": "https://celeste.ink/wiki/Main_Page",
    "game_page": "https://celeste.ink/wiki/Celeste",
    "chapters_category": "https://celeste.ink/wiki/Category%3AChapters",
    "main_chapter_articles": "https://celeste.ink/wiki/Category%3AMain_chapter_articles",
    "modes": "https://celeste.ink/wiki/Modes",
    "assist_mode": "https://celeste.ink/wiki/Assist_Mode",
    "variant_mode": "https://celeste.ink/wiki/Variant_Mode",
    "strawberries": "https://celeste.ink/wiki/Strawberries",
}


def fetch_page(url: str) -> str:
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
    }
    resp = requests.get(url, headers=headers, timeout=20)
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


def scrape_celeste_wiki(pause_seconds: float = 2.0) -> None:
    print(f"Saving raw Celeste wiki pages into: {RAW_WIKI_DIR}")

    for slug, url in tqdm(WIKI_PAGES.items(), desc="Scraping Celeste wiki"):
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
    scrape_celeste_wiki()
