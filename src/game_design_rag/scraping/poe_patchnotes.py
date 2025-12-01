import json
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parents[3]

OUT_DIR = BASE_DIR / "data" / "raw" / "poe" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# Path of Exile Steam app id
STEAM_API = (
    "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/"
    "?appid=238960&count=100&maxlength=5000&format=json"
)

# Official GGG patch notes landing page (we just save HTML for now)
GGG_PATCH_NOTES_INDEX = "https://www.pathofexile.com/forum/view-forum/patch-notes"


def scrape_steam_api():
    """Fetch PoE news (including patch notes) from Steam API."""
    print("📌 Scraping Steam API patch notes for PoE...")
    resp = requests.get(STEAM_API, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    out = OUT_DIR / "steam_patchnotes.json"
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"✔ Steam patch notes saved → {out}")


def scrape_ggg_patch_index():
    """Download GGG's patch notes index page (forum listing)."""
    print("📌 Scraping GGG patch notes index page...")
    resp = requests.get(GGG_PATCH_NOTES_INDEX, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    html = resp.text

    out = OUT_DIR / "ggg_patch_notes_index.html"
    out.write_text(html, encoding="utf-8")
    print(f"✔ GGG patch notes index saved → {out}")


def scrape_poe_patch_notes():
    scrape_steam_api()

    # GGG may sometimes be picky about bots; if this ever 403s, you can comment it out.
    try:
        scrape_ggg_patch_index()
    except Exception as e:
        print(f"⚠ Could not fetch GGG patch index: {e}")

    print(f"\n✅ PoE patch notes downloaded → {OUT_DIR}")


if __name__ == "__main__":
    scrape_poe_patch_notes()
