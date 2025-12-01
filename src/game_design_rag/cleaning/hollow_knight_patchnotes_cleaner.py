import json
from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "hollow_knight" / "patch_notes"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "hollow_knight" / "patch_notes"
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

    # Typical PCGamingWiki content container
    main = soup.find("div", {"class": "mw-parser-output"}) or soup

    for tag in main.find_all(["script", "style", "noscript"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)

    out = CLEAN_DIR / "pcgamingwiki_changelog.txt"
    out.write_text(text, encoding="utf-8")
    print(f"✔ Cleaned PCGamingWiki changelog → {out}")


def clean_github_patch_notes():
    src = RAW_DIR / "github_patch_notes.txt"
    if not src.exists():
        print("⚠ github_patch_notes.txt not found, skipping.")
        return

    text = src.read_text(encoding="utf-8", errors="ignore")
    # Light normalization
    lines = [line.rstrip() for line in text.splitlines()]
    cleaned = "\n".join(lines)

    out = CLEAN_DIR / "github_patch_notes_clean.txt"
    out.write_text(cleaned, encoding="utf-8")
    print(f"✔ Cleaned GitHub patch notes → {out}")


def clean_all_patch_notes():
    print(f"Cleaning patch notes from: {RAW_DIR}")
    clean_steam_patchnotes()
    clean_pcgamingwiki_changelog()
    clean_github_patch_notes()
    print(f"✅ All cleaned patch notes stored in → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_patch_notes()
