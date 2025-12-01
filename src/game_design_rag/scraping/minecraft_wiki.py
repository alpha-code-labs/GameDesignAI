import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "minecraft" / "wiki"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Use Wikipedia + Fandom instead of minecraft.wiki (which blocks bots)
HUB_PAGES = [
    # High-level overview
    ("main_page",   "https://en.wikipedia.org/wiki/Minecraft"),

    # Fandom hub pages for mechanics
    ("gameplay",    "https://minecraft.fandom.com/wiki/Gameplay"),
    ("biomes",      "https://minecraft.fandom.com/wiki/Biome"),
    ("mobs",        "https://minecraft.fandom.com/wiki/Mob"),
    ("blocks",      "https://minecraft.fandom.com/wiki/Block"),
    ("items",       "https://minecraft.fandom.com/wiki/Item"),
    ("redstone",    "https://minecraft.fandom.com/wiki/Redstone"),
    ("enchanting",  "https://minecraft.fandom.com/wiki/Enchanting"),
]


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_html(slug: str, html: str) -> Path:
    path = OUT_DIR / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return path


def html_to_text(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    # Try MediaWiki-style content container first
    main = (
        soup.find("div", {"class": "mw-parser-output"})
        or soup.find(id="content")
        or soup
    )

    for tag in main.find_all(
        ["script", "style", "noscript", "footer", "nav", "header"]
    ):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def save_text(slug: str, text: str) -> Path:
    path = OUT_DIR / f"{slug}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def scrape_minecraft_wiki():
    print(f"📌 Scraping Minecraft wiki hub pages → {OUT_DIR}")

    for slug, url in tqdm(HUB_PAGES, desc="Minecraft wiki pages"):
        try:
            html = fetch(url)
            html_path = save_html(slug, html)
            text = html_to_text(html)
            txt_path = save_text(slug, text)

            print(f"\n✔ Saved '{slug}':")
            print(f"   HTML → {html_path}")
            print(f"   Text → {txt_path}")

            time.sleep(1.5)
        except Exception as e:
            print(f"\n❌ Error fetching {slug} ({url}): {e}")

    print(f"\n✅ Finished scraping Minecraft wiki hub pages → {OUT_DIR}")


if __name__ == "__main__":
    scrape_minecraft_wiki()
