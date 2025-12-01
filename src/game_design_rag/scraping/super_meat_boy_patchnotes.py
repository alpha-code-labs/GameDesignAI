import json
import requests
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "super_meat_boy" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# Super Meat Boy Steam app id: 40800
STEAM_API = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/?appid=40800&count=100&maxlength=5000&format=json"

# PCGamingWiki page for Super Meat Boy (contains changelog section)
PCGW_CHANGELOG = "https://www.pcgamingwiki.com/wiki/Super_Meat_Boy"


def scrape_steam_api():
    print("📌 Scraping Steam API patch notes for Super Meat Boy...")
    resp = requests.get(STEAM_API, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    data = resp.json()

    out_path = OUT_DIR / "steam_patchnotes.json"
    out_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"✔ Steam patch notes saved → {out_path}")


def scrape_pcgamingwiki():
    print("📌 Scraping PCGamingWiki changelog for Super Meat Boy...")
    resp = requests.get(PCGW_CHANGELOG, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    html = resp.text

    out_path = OUT_DIR / "pcgamingwiki_changelog.html"
    out_path.write_text(html, encoding="utf-8")
    print(f"✔ PCGW changelog saved → {out_path}")


def scrape_super_meat_boy_patch_notes():
    scrape_steam_api()
    scrape_pcgamingwiki()
    print(f"\n✅ Super Meat Boy patch notes downloaded → {OUT_DIR}")


if __name__ == "__main__":
    scrape_super_meat_boy_patch_notes()
