import json
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parents[3]

OUT_DIR = BASE_DIR / "data" / "raw" / "celeste" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# Celeste app id on Steam
STEAM_API = (
    "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/"
    "?appid=504230&count=100&maxlength=5000&format=json"
)

# Known community changelog page (PCGamingWiki)
PCGW_CHANGELOG = "https://www.pcgamingwiki.com/wiki/Celeste"


def scrape_steam_api():
    """Fetch Celeste news (including patch notes) from Steam API."""
    print("📌 Scraping Steam API patch notes for Celeste...")
    resp = requests.get(STEAM_API, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    data = resp.json()

    out = OUT_DIR / "steam_patchnotes.json"
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"✔ Steam patch notes saved → {out}")


def scrape_pcgamingwiki():
    """Download PCGamingWiki Celeste page for changelog data."""
    print("📌 Scraping PCGamingWiki changelog for Celeste...")
    resp = requests.get(PCGW_CHANGELOG, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    html = resp.text

    out = OUT_DIR / "pcgamingwiki_changelog.html"
    out.write_text(html, encoding="utf-8")
    print(f"✔ PCGW changelog saved → {out}")


def scrape_celeste_patch_notes():
    scrape_steam_api()
    scrape_pcgamingwiki()
    print(f"\n✅ Celeste patch notes downloaded → {OUT_DIR}")


if __name__ == "__main__":
    scrape_celeste_patch_notes()
