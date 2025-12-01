import time
import json
import requests
from pathlib import Path
from bs4 import BeautifulSoup
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "hollow_knight" / "patch_notes"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

STEAM_API = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/?appid=367520&count=100&maxlength=5000&format=json"
PCGW_CHANGELOG = "https://www.pcgamingwiki.com/wiki/Hollow_Knight"
GITHUB_PATCHES = "https://raw.githubusercontent.com/virustotal/hollow-knight-patches/main/patch_notes.txt"


# ------------------------------
# Steam API Scrape (works)
# ------------------------------

def scrape_steam_api():
    print("📌 Scraping Steam API patch notes...")
    resp = requests.get(STEAM_API, headers=HEADERS, timeout=20)
    data = resp.json()

    with open(OUT_DIR / "steam_patchnotes.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print("✔ Steam patch notes saved")



# ------------------------------
# PCGamingWiki Changelog
# ------------------------------

def scrape_pcgamingwiki():
    print("📌 Scraping PCGamingWiki changelog...")
    html = requests.get(PCGW_CHANGELOG, headers=HEADERS, timeout=20).text

    path = OUT_DIR / "pcgamingwiki_changelog.html"
    path.write_text(html, encoding="utf-8")

    print("✔ PCGW changelog saved")



# ------------------------------
# GitHub Patches
# ------------------------------

def scrape_github_patches():
    print("📌 Downloading GitHub patch archive...")
    text = requests.get(GITHUB_PATCHES, headers=HEADERS, timeout=20).text

    path = OUT_DIR / "github_patch_notes.txt"
    path.write_text(text, encoding="utf-8")

    print("✔ GitHub patch notes saved")



# ------------------------------
# MAIN
# ------------------------------

def scrape_hollow_knight_patch_notes():
    scrape_steam_api()
    scrape_pcgamingwiki()
    scrape_github_patches()

    print(f"\n✅ Hollow Knight patch notes fully downloaded → {OUT_DIR}")


if __name__ == "__main__":
    scrape_hollow_knight_patch_notes()
