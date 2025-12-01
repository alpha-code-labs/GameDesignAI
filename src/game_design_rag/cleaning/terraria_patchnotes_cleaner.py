import json
from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "terraria" / "patch_notes"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "terraria" / "patch_notes"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def clean_steam_patchnotes():
    src = RAW_DIR / "steam_patchnotes.json"
    if not src.exists():
        print("⚠ steam_patchnotes.json not found, skipping.")
        return

    data = json.loads(src.read_text(encoding="utf-8"))
    items = data.get("appnews", {}).get("newsitems", [])

    lines = []
    for item in items:
        title = item.get("title", "").strip()
        contents = item.get("contents", "").strip()
        if not contents:
            continue
        lines.append(f"# {title}")
        lines.append(contents)
        lines.append("\n" + "-" * 60 + "\n")

    out = CLEAN_DIR / "steam_patchnotes.txt"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"✔ Cleaned Steam patch notes → {out}")


def clean_pcgamingwiki_changelog():
    src = RAW_DIR / "pcgamingwiki_changelog.html"
    if not src.exists():
        print("⚠ pcgamingwiki_changelog.html not found, skipping.")
        return

    html = src.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "lxml")

    main = soup.find("div", {"class": "mw-parser-output"}) or soup
    for tag in main.find_all(["script", "style", "noscript"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)

    out = CLEAN_DIR / "pcgamingwiki_changelog.txt"
    out.write_text(text, encoding="utf-8")
    print(f"✔ Cleaned PCGamingWiki changelog → {out}")


def clean_terraria_wiki_changelog():
    src = RAW_DIR / "terraria_wiki_changelog.html"
    if not src.exists():
        print("⚠ terraria_wiki_changelog.html not found, skipping.")
        return

    html = src.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "lxml")

    main = soup.find("div", {"class": "mw-parser-output"}) or soup
    for tag in main.find_all(["script", "style", "noscript"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)

    out = CLEAN_DIR / "terraria_wiki_changelog.txt"
    out.write_text(text, encoding="utf-8")
    print(f"✔ Cleaned Terraria wiki changelog → {out}")


def clean_all_terraria_patchnotes():
    print(f"Cleaning Terraria patch notes from: {RAW_DIR}")
    clean_steam_patchnotes()
    clean_pcgamingwiki_changelog()
    clean_terraria_wiki_changelog()
    print(f"✅ All cleaned Terraria patch notes stored in → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_terraria_patchnotes()
