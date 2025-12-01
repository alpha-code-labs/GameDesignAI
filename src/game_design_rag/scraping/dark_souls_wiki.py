import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "dark_souls" / "wiki"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Core hub pages for Dark Souls 1 on Fextralife
HUB_PAGES = [
    ("main_page", "https://darksouls.wiki.fextralife.com/Dark+Souls+Wiki"),
    ("classes",   "https://darksouls.wiki.fextralife.com/Classes"),
    ("stats",     "https://darksouls.wiki.fextralife.com/Stats"),
    ("enemies",   "https://darksouls.wiki.fextralife.com/Enemies"),
    ("bosses",    "https://darksouls.wiki.fextralife.com/Bosses"),
    ("places",    "https://darksouls.wiki.fextralife.com/Places"),
    ("weapons",   "https://darksouls.wiki.fextralife.com/Weapons"),
    ("armor",     "https://darksouls.wiki.fextralife.com/Armor"),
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

    # Strip obvious boilerplate
    for tag in soup.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    # Fextralife tends to wrap main content in #wiki-content or .wiki_content
    main = (
        soup.find(id="wiki-content")
        or soup.find("div", {"class": "wiki_content"})
        or soup
    )

    text = main.get_text(separator="\n", strip=True)
    return text


def save_text(slug: str, text: str) -> Path:
    path = OUT_DIR / f"{slug}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def scrape_dark_souls_wiki():
    print(f"📌 Scraping Dark Souls wiki hub pages → {OUT_DIR}")

    for slug, url in tqdm(HUB_PAGES, desc="Dark Souls wiki pages"):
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

    print(f"\n✅ Finished scraping Dark Souls wiki hub pages → {OUT_DIR}")


if __name__ == "__main__":
    scrape_dark_souls_wiki()
