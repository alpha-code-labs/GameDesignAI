import json
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parents[3]

OUT_DIR = BASE_DIR / "data" / "raw" / "dead_cells" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# Dead Cells Steam app id = 588650
STEAM_API = (
    "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/"
    "?appid=588650&count=100&maxlength=5000&format=json"
)


def scrape_steam_api():
    """Fetch Dead Cells news (including patch notes) from Steam API."""
    print("📌 Scraping Steam API patch notes for Dead Cells...")
    resp = requests.get(STEAM_API, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    data = resp.json()

    out = OUT_DIR / "steam_patchnotes.json"
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"✔ Steam patch notes saved → {out}")


def scrape_dead_cells_patch_notes():
    scrape_steam_api()
    print(f"\n✅ Dead Cells patch notes downloaded → {OUT_DIR}")


if __name__ == "__main__":
    scrape_dead_cells_patch_notes()
