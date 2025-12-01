import json
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parents[3]

OUT_DIR = BASE_DIR / "data" / "raw" / "ori" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# Ori and the Blind Forest (Definitive Edition) Steam app id: 387290
# If you want Will of the Wisps later, its app id is 1057090.
ORI_BLIND_FOREST_STEAM_API = (
    "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/"
    "?appid=387290&count=100&maxlength=5000&format=json"
)


def scrape_steam_api():
    """Fetch Ori news (inc. patch notes) from Steam API."""
    print("📌 Scraping Steam API patch notes for Ori (Blind Forest)...")
    resp = requests.get(ORI_BLIND_FOREST_STEAM_API, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    data = resp.json()

    out = OUT_DIR / "steam_patchnotes_blind_forest.json"
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"✔ Steam patch notes saved → {out}")


def scrape_ori_patch_notes():
    scrape_steam_api()
    print(f"\n✅ Ori patch notes downloaded → {OUT_DIR}")


if __name__ == "__main__":
    scrape_ori_patch_notes()
