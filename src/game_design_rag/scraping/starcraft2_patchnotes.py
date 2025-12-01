import time
import json
import requests
from pathlib import Path
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "starcraft_2" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Blizzard SC2 news feed (includes patch notes / hotfixes)
BLIZZ_FEED = "https://news.blizzard.com/en-us/feed/starcraft-2"

# Liquipedia patch / balance overview pages
LIQUIPEDIA_PAGES = [
    "https://liquipedia.net/starcraft2/Patches",
    "https://liquipedia.net/starcraft2/List_of_StarCraft_II_Balance_Changes/Wings_of_Liberty",
    "https://liquipedia.net/starcraft2/List_of_StarCraft_II_Balance_Changes/Heart_of_the_Swarm",
    "https://liquipedia.net/starcraft2/List_of_StarCraft_II_Balance_Changes/Legacy_of_the_Void",
]


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_text(name: str, text: str):
    path = OUT_DIR / name
    path.write_text(text, encoding="utf-8")
    return path


# -------------------------------------------------
# 1) Blizzard feed + individual patch-note articles
# -------------------------------------------------

def scrape_blizzard_feed_and_articles():
    print("📌 Scraping Blizzard SC2 news feed...")
    xml = fetch(BLIZZ_FEED)
    save_text("blizzard_sc2_feed.xml", xml)

    soup = BeautifulSoup(xml, "xml")

    items = soup.find_all("item")
    print(f"Found {len(items)} feed items")

    patch_links = []
    for it in items:
        title_tag = it.find("title")
        link_tag = it.find("link")
        if not title_tag or not link_tag:
            continue

        title = title_tag.get_text(strip=True)
        link = link_tag.get_text(strip=True)

        # Keep only likely patch-related posts
        if any(kw in title.lower() for kw in ["patch notes", "hotfix", "balance update"]):
            patch_links.append((title, link))

    print(f"Filtered {len(patch_links)} patch-related items")

    for i, (title, link) in tqdm(list(enumerate(patch_links[:40])), desc="Blizzard patch articles"):
        try:
            html = fetch(link)
            filename = f"blizzard_patch_{i:02d}.html"
            save_text(filename, html)
            print(f"✔ Saved '{title}' → {filename}")
        except Exception as e:
            print(f"❌ Error fetching {link}: {e}")
        time.sleep(1.0)


# -------------------------------------------------
# 2) Liquipedia overview / balance change pages
# -------------------------------------------------

def scrape_liquipedia_patch_pages():
    print(f"📌 Scraping {len(LIQUIPEDIA_PAGES)} Liquipedia patch/balance pages...")

    for url in tqdm(LIQUIPEDIA_PAGES, desc="Liquipedia pages"):
        try:
            html = fetch(url)
            # simple filename: liquipedia_<index>.html
            idx = LIQUIPEDIA_PAGES.index(url)
            filename = f"liquipedia_{idx:02d}.html"
            save_text(filename, html)
            print(f"✔ Saved {url} → {filename}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)


# -------------------------------------------------
# MAIN
# -------------------------------------------------

def scrape_starcraft2_patch_notes():
    scrape_blizzard_feed_and_articles()
    scrape_liquipedia_patch_pages()
    print(f"\n✅ StarCraft II patch notes raw data saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_starcraft2_patch_notes()
