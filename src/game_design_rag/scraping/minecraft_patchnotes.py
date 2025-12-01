import time
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parents[3]

OUT_DIR = BASE_DIR / "data" / "raw" / "minecraft" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

PATCH_SOURCES = {
    # Big consolidated Java version history (wiki)
    "java_version_history": "https://minecraft.fandom.com/wiki/Java_Edition_version_history",

    # Official Mojang release + snapshot changelog indexes
    "release_changelogs_index": "https://feedback.minecraft.net/hc/en-us/sections/360001186971-Release-Changelogs",
    "snapshot_changelogs_index": "https://feedback.minecraft.net/hc/en-us/sections/360002267532-Snapshot-Information-and-Changelogs",

    # A couple of recent official Java update articles (examples)
    "java_1_21_9": "https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-9",
    "java_1_21_10": "https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-10",
}


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_html(slug: str, html: str) -> Path:
    path = OUT_DIR / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return path


def scrape_minecraft_patch_notes():
    print(f"📌 Scraping Minecraft patch-note sources → {OUT_DIR}")

    for slug, url in PATCH_SOURCES.items():
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {slug} ({url}) → {out_path}")
            time.sleep(1.0)
        except Exception as e:
            print(f"❌ Error fetching {slug} ({url}): {e}")

    print(f"\n✅ All Minecraft patch-note sources downloaded → {OUT_DIR}")


if __name__ == "__main__":
    scrape_minecraft_patch_notes()
