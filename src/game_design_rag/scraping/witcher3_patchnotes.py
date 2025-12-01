import json
from pathlib import Path
import requests

from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "witcher_3" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# Steam appid for The Witcher 3: Wild Hunt
STEAM_API = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/?appid=292030&count=100&maxlength=5000&format=json"

# GOG changelog (PC)
GOG_CHANGELOG = "https://www.gog.com/game/the_witcher_3_wild_hunt_game_of_the_year_edition"

# PCGamingWiki changelog
PCGW_CHANGELOG = "https://www.pcgamingwiki.com/wiki/The_Witcher_3:_Wild_Hunt"


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    return resp.text


def save_text(path: Path, text: str):
    path.write_text(text, encoding="utf-8")
    return path


def scrape_steam_api():
    print("📌 Scraping Steam API patch/news for Witcher 3...")
    resp = requests.get(STEAM_API, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    out = OUT_DIR / "steam_patchnotes.json"
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"✔ Steam patch/news saved → {out}")


def scrape_gog_changelog():
    print("📌 Scraping GOG changelog page...")
    html = fetch(GOG_CHANGELOG)
    out = OUT_DIR / "gog_changelog.html"
    save_text(out, html)
    print(f"✔ GOG changelog saved → {out}")


def scrape_pcgamingwiki_changelog():
    print("📌 Scraping PCGamingWiki changelog...")
    html = fetch(PCGW_CHANGELOG)
    out = OUT_DIR / "pcgamingwiki_changelog.html"
    save_text(out, html)
    print(f"✔ PCGamingWiki changelog saved → {out}")


def scrape_witcher3_patch_notes():
    scrape_steam_api()
    scrape_gog_changelog()
    scrape_pcgamingwiki_changelog()

    print(f"\n✅ Witcher 3 patch-note sources saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_witcher3_patch_notes()
