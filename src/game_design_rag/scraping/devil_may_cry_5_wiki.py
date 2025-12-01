import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

# -------------------------------------------------
# Paths
# -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "devil_may_cry_5" / "wiki"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# -------------------------------------------------
# Wiki pages to scrape
# (only URLs we’ve confirmed exist)
# -------------------------------------------------
WIKI_PAGES = {
    "main_page": "https://en.wikipedia.org/wiki/Devil_May_Cry_5",
    "game_page": "https://devilmaycry.fandom.com/wiki/Devil_May_Cry_5",
    "walkthrough": "https://devilmaycry.fandom.com/wiki/Devil_May_Cry_5_walkthrough",
    "enemies": "https://devilmaycry.fandom.com/wiki/Enemies_in_Devil_May_Cry_5",
}


# -------------------------------------------------
# Helpers
# -------------------------------------------------
def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_html_and_text(slug: str, html: str):
    html_path = OUT_DIR / f"{slug}.html"
    txt_path = OUT_DIR / f"{slug}.txt"

    html_path.write_text(html, encoding="utf-8")

    soup = BeautifulSoup(html, "lxml")
    # Generic main content extraction – works decently for both Wikipedia & Fandom
    main = (
        soup.find("main")
        or soup.find("article")
        or soup.find("div", id="content")
        or soup
    )
    text = main.get_text("\n", strip=True)
    txt_path.write_text(text, encoding="utf-8")

    print(f"✔ Saved '{slug}':")
    print(f"   HTML → {html_path}")
    print(f"   Text → {txt_path}")


# -------------------------------------------------
# Main scraper
# -------------------------------------------------
def scrape_devil_may_cry_5_wiki():
    print("📌 Scraping Devil May Cry 5 wiki pages...")

    for slug, url in tqdm(list(WIKI_PAGES.items()), desc="DMC5 Wiki Pages"):
        try:
            html = fetch(url)
            save_html_and_text(slug, html)
            time.sleep(1.5)
        except Exception as e:
            print(f"❌ Error fetching {slug} ({url}): {e}")

    print(f"\n✅ All Devil May Cry 5 wiki pages saved → {OUT_DIR}")


if __name__ == "__main__":
    scrape_devil_may_cry_5_wiki()
