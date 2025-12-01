import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
RAW_WIKI_DIR = BASE_DIR / "data" / "raw" / "super_meat_boy" / "wiki"
RAW_WIKI_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Core hub pages for Super Meat Boy (Fandom wiki)
WIKI_PAGES = {
    "main_page": "https://supermeatboy.fandom.com/wiki/Super_Meat_Boy_Wiki",
    "chapters": "https://supermeatboy.fandom.com/wiki/Chapters",
    "characters": "https://supermeatboy.fandom.com/wiki/Characters",
    "enemies": "https://supermeatboy.fandom.com/wiki/Category:Enemies",
    "hazards": "https://supermeatboy.fandom.com/wiki/Traps",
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

    # Fandom content area
    main = soup.find("div", {"class": "page-content"}) or soup
    text = main.get_text(separator="\n", strip=True)
    return text


def save_quick_text(slug: str, text: str) -> Path:
    path = RAW_WIKI_DIR / f"{slug}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def scrape_super_meat_boy_wiki(pause_seconds: float = 2.0) -> None:
    print(f"Saving Super Meat Boy wiki pages into: {RAW_WIKI_DIR}")

    for slug, url in tqdm(WIKI_PAGES.items(), desc="Super Meat Boy wiki"):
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
    scrape_super_meat_boy_wiki()
