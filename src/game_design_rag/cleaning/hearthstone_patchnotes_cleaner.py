from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "hearthstone" / "patch_notes"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "hearthstone" / "patch_notes"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_patch_text(html: str) -> str:
    """
    Extract main patch-note content from Blizzard / wiki pages.
    We'll try a few common containers and fall back to whole doc.
    """
    soup = BeautifulSoup(html, "lxml")

    candidates = [
        soup.find("article"),
        soup.find("main"),
        soup.find("div", {"class": "Body"}),
        soup.find("div", {"class": "ArticleBody"}),
        soup.find("div", {"class": "mw-parser-output"}),
        soup.find("div", {"id": "content"}),
    ]
    main = next((c for c in candidates if c), soup)

    # Strip obvious junk
    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_hearthstone_patch_notes():
    print(f"Cleaning Hearthstone patch notes from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        clean_text = extract_patch_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(clean_text, encoding="utf-8")

        print(f"✔ Cleaned: {slug} → {out_path}")

    print(f"\n✅ All Hearthstone patch notes cleaned → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_hearthstone_patch_notes()
