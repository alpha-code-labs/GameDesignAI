import json
from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "poe" / "patch_notes"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "poe" / "patch_notes"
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


def clean_ggg_patch_index():
    src = RAW_DIR / "ggg_patch_notes_index.html"
    if not src.exists():
        print("⚠ ggg_patch_notes_index.html not found, skipping.")
        return

    html = src.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "lxml")

    main = soup.find("div", {"id": "content"}) or soup

    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)

    out = CLEAN_DIR / "ggg_patch_notes_index.txt"
    out.write_text(text, encoding="utf-8")
    print(f"✔ Cleaned GGG patch index → {out}")


def clean_all_poe_patch_notes():
    print(f"Cleaning PoE patch notes from: {RAW_DIR}")
    clean_steam_patchnotes()
    clean_ggg_patch_index()
    print(f"✅ All cleaned PoE patch notes stored in → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_poe_patch_notes()
