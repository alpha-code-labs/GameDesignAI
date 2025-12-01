import time
import requests
from pathlib import Path
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]

OUT_DIR = BASE_DIR / "data" / "raw" / "starcraft2" / "wiki"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

PAGES = {
    "main_page": "https://starcraft.fandom.com/wiki/StarCraft_II",
    "units_list": "https://starcraft.fandom.com/wiki/List_of_StarCraft_II_units",
    "terran_units": "https://starcraft.fandom.com/wiki/Category:StarCraft_II_Terran_units",
    "protoss_units": "https://starcraft.fandom.com/wiki/Category:StarCraft_II_Protoss_units",
    "zerg_units": "https://starcraft.fandom.com/wiki/Category:StarCraft_II_Zerg_units",
}


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_html_and_text(slug: str, html: str):
    html_path = OUT_DIR / f"{slug}.html"
    html_path.write_text(html, encoding="utf-8")

    # simple text extraction
    soup = BeautifulSoup(html, "lxml")
    main = soup.find("div", {"class": "mw-parser-output"}) or soup
    for tag in main.find_all(["script", "style", "noscript"]):
        tag.decompose()
    text = main.get_text(separator="\n", strip=True)

    txt_path = OUT_DIR / f"{slug}.txt"
    txt_path.write_text(text, encoding="utf-8")

    return html_path, txt_path


def scrape_starcraft2_wiki():
    print(f"📌 Scraping StarCraft II wiki hub pages into {OUT_DIR}")

    for slug, url in tqdm(PAGES.items(), desc="StarCraft II wiki"):
        try:
            html = fetch(url)
            html_path, txt_path = save_html_and_text(slug, html)
            print(f"\n✔ Saved '{slug}':")
            print(f"   HTML → {html_path}")
            print(f"   Text → {txt_path}")
        except Exception as e:
            print(f"\n❌ Error fetching {slug} ({url}): {e}")
        time.sleep(1.0)

    print(f"\n✅ Finished scraping StarCraft II wiki hub pages → {OUT_DIR}")


if __name__ == "__main__":
    scrape_starcraft2_wiki()
