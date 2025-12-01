import os
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm


# Base output directory for raw Hollow Knight wiki pages
BASE_DIR = Path(__file__).resolve().parents[3]  # goes up to project root
RAW_WIKI_DIR = BASE_DIR / "data" / "raw" / "hollow_knight" / "wiki"

# Make sure the directory exists
RAW_WIKI_DIR.mkdir(parents=True, exist_ok=True)


# A SMALL INITIAL LIST OF IMPORTANT HOLLOW KNIGHT WIKI PAGES
WIKI_PAGES = {
    "main_page": "https://hollowknight.wiki/w/Hollow_Knight_Wiki",
    "enemies": "https://hollowknight.wiki/w/Category%3AEnemies_%28Hollow_Knight%29",
    "bosses": "https://hollowknight.wiki/w/Category%3ABosses_%28Hollow_Knight%29",
    "charms": "https://hollowknight.wiki/w/Charms",
    "areas": "https://hollowknight.wiki/w/Category%3AAreas_%28Hollow_Knight%29",
}


def fetch_page(url: str) -> str:
    """
    Download a single page and return its HTML text.
    Raises an exception if the request fails.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
    }
    resp = requests.get(url, headers=headers, timeout=20)
    resp.raise_for_status()
    return resp.text


def save_raw_html(slug: str, html: str) -> Path:
    """
    Save raw HTML to a file named <slug>.html in RAW_WIKI_DIR.
    Returns the file path.
    """
    filename = RAW_WIKI_DIR / f"{slug}.html"
    filename.write_text(html, encoding="utf-8")
    return filename


def quick_clean_to_text(html: str) -> str:
    """
    (Optional) Quick clean: extract main content text.
    We still keep the raw HTML separately; this is just to sanity-check content.
    """
    soup = BeautifulSoup(html, "lxml")

    # Most Fandom wikis have content inside div with id 'content' or class 'page-content'
    main = soup.find("div", {"class": "page-content"}) or soup.find("div", {"id": "content"}) or soup

    # Get text with minimal extra whitespace
    text = main.get_text(separator="\n", strip=True)
    return text


def save_quick_text(slug: str, text: str) -> Path:
    """
    Save a quick text-only version alongside the HTML for debugging.
    """
    txt_path = RAW_WIKI_DIR / f"{slug}.txt"
    txt_path.write_text(text, encoding="utf-8")
    return txt_path


def scrape_hollow_knight_wiki(pause_seconds: float = 2.0) -> None:
    """
    Download a small set of important Hollow Knight wiki pages
    and save both raw HTML and a quick text version.
    """
    print(f"Saving raw Hollow Knight wiki pages into: {RAW_WIKI_DIR}")

    for slug, url in tqdm(WIKI_PAGES.items(), desc="Scraping Hollow Knight wiki"):
        try:
            html = fetch_page(url)
            html_path = save_raw_html(slug, html)
            text = quick_clean_to_text(html)
            txt_path = save_quick_text(slug, text)

            print(f"\n✅ Saved '{slug}':")
            print(f"   HTML → {html_path}")
            print(f"   Text → {txt_path}")

            time.sleep(pause_seconds)  # be polite to the site
        except Exception as e:
            print(f"\n❌ Error fetching {slug} ({url}): {e}")


if __name__ == "__main__":
    scrape_hollow_knight_wiki()
