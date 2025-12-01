import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "hearthstone" / "patch_notes"
RAW_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# A small, focused set of patch-note-style pages
PATCH_PAGES = {
    # Wiki index of all patches
    "wiki_patches_index": "https://hearthstone.wiki.gg/wiki/Patches",

    # A few recent official Blizzard patch notes
    "patch_34_0_2": "https://hearthstone.blizzard.com/en-gb/news/24247520",   # 34.0.2 balance patch
    "patch_34_0": "https://hearthstone.blizzard.com/en-gb/news/24243857",     # 34.0 expansion prep
    "patch_33_6_2": "https://hearthstone.blizzard.com/en-gb/news/24240524",   # 33.6.2 BG changes
    "patch_33_6": "https://hearthstone.blizzard.com/en-gb/news/24232759",     # 33.6 big patch
    "patch_33_4_2": "https://hearthstone.blizzard.com/en-gb/news/24223779",   # 33.4.2
    "patch_33_4": "https://hearthstone.blizzard.com/en-gb/news/24229030",     # 33.4
}


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_html(slug: str, html: str) -> Path:
    path = RAW_DIR / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return path


def quick_clean_to_text(html: str) -> str:
    """
    Light inline clean so you can eyeball content quickly if needed.
    Full cleaning + chunking will still happen in later steps.
    """
    soup = BeautifulSoup(html, "lxml")

    # Try to grab main blog/article area
    candidates = [
        soup.find("main"),
        soup.find("article"),
        soup.find("div", {"class": "Body"}),
        soup.find("div", {"class": "ArticleBody"}),
        soup.find("div", {"class": "mw-parser-output"}),
    ]
    main = next((c for c in candidates if c), soup)

    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def save_quick_text(slug: str, text: str) -> Path:
    path = RAW_DIR / f"{slug}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def scrape_hearthstone_patch_notes(pause_seconds: float = 2.0) -> None:
    print(f"📌 Saving Hearthstone patch notes pages into: {RAW_DIR}")

    for slug, url in tqdm(PATCH_PAGES.items(), desc="Scraping Hearthstone patch notes"):
        try:
            html = fetch(url)
            html_path = save_html(slug, html)
            text = quick_clean_to_text(html)
            txt_path = save_quick_text(slug, text)

            print(f"\n✅ Saved '{slug}':")
            print(f"   HTML → {html_path}")
            print(f"   Text → {txt_path}")

            time.sleep(pause_seconds)
        except Exception as e:
            print(f"\n❌ Error fetching {slug} ({url}): {e}")

    print(f"\n✅ Finished scraping Hearthstone patch notes pages → {RAW_DIR}")


if __name__ == "__main__":
    scrape_hearthstone_patch_notes()
