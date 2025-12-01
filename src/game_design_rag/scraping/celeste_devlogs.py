import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "celeste" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Celeste design / dev articles
DEVLOG_URLS = [
    # Level design & philosophy
    "https://medium.com/@josephdiamond115/the-award-winning-level-design-in-celeste-c2acb315bf79",
    "https://caseyjarmes.wordpress.com/2020/09/15/celeste-level-design-case-study/",
    "https://primedpixel.github.io/posts/lessons-ive-learnt-from-celestes-level-design/",
    "https://www.pointnthink.fr/en/celeste-philosophy/",
    "https://www.anuflora.com/game/?p=4567",
    "https://hookshotchargebeamrevive.com/2018/07/17/celeste-ial-game-design/",
    "https://www.derekexmachina.com/blog/2019/5/05/celeste-and-the-symbiotic-relationship-with-difficulty-and-narrative",

    # Assist mode / accessibility / dev voice
    "https://uxdesign.cc/the-hidden-lessons-of-trust-and-transparency-from-celestes-assist-mode-5b49928ea69a",
    "https://halfcoordinated.medium.com/gaming-accessibility-and-language-my-full-interview-response-regarding-celestes-assist-mode-b52ee22d6821",
    "https://pixelpoppers.com/2019/10/assist-mode-is-great-id-like-a-forgive-mode-too/",
    "https://maddythorson.medium.com/four-years-of-celeste-7dccdcc3f7f4",
]


def slugify(url: str) -> str:
    """
    Turn a URL into a safe filename slug.
    """
    path = url.split("://", 1)[-1]
    path = path.rstrip("/")
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", path)
    return slug.strip("_").lower()


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_html(slug: str, html: str) -> Path:
    path = OUT_DIR / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return path


def scrape_celeste_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Celeste...")
    for url in tqdm(DEVLOG_URLS, desc="Celeste devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Celeste devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_celeste_devlogs()
