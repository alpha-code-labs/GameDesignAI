import json
import requests
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "terraria" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# Steam app id for Terraria
STEAM_API = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/?appid=105600&count=100&maxlength=5000&format=json"

# PCGamingWiki changelog section
PCGW_CHANGELOG = "https://www.pcgamingwiki.com/wiki/Terraria"

# Terraria wiki changelog (1.4+)
TERRARIA_WIKI_CHANGELOG = "https://terraria.wiki.gg/wiki/Changelog"


def scrape_steam_api():
    print("📌 Scraping Steam API patch notes for Terraria...")
    resp = requests.get(STEAM_API, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    data = resp.json()

    out = OUT_DIR / "steam_patchnotes.json"
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"✔ Steam patch notes saved → {out}")


def scrape_pcgamingwiki():
    print("📌 Scraping PCGamingWiki changelog for Terraria...")
    resp = requests.get(PCGW_CHANGELOG, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    html = resp.text

    out = OUT_DIR / "pcgamingwiki_changelog.html"
    out.write_text(html, encoding="utf-8")
    print(f"✔ PCGW changelog saved → {out}")


def scrape_terraria_wiki_changelog():
    print("📌 Scraping official Terraria wiki changelog...")
    resp = requests.get(TERRARIA_WIKI_CHANGELOG, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    html = resp.text

    out = OUT_DIR / "terraria_wiki_changelog.html"
    out.write_text(html, encoding="utf-8")
    print(f"✔ Terraria wiki changelog saved → {out}")


def scrape_terraria_patch_notes():
    scrape_steam_api()
    scrape_pcgamingwiki()
    scrape_terraria_wiki_changelog()
    print(f"\n✅ All Terraria patch notes downloaded → {OUT_DIR}")


if __name__ == "__main__":
    scrape_terraria_patch_notes()
