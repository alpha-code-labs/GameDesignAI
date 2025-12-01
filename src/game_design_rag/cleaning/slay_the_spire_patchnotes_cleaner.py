import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "slay_the_spire" / "patch_notes"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "slay_the_spire" / "patch_notes"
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
    print(f"✔ Cleaned Slay the Spire Steam patch notes → {out}")


def clean_all_patch_notes():
    print(f"Cleaning Slay the Spire patch notes from: {RAW_DIR}")
    clean_steam_patchnotes()
    print(f"✅ All cleaned Slay the Spire patch notes stored in → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_patch_notes()
