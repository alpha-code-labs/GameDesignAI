from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "overwatch" / "patch_notes"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "overwatch" / "patch_notes"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_main_text(html: str) -> str:
    """
    Extract main Overwatch patch-note content.
    We try common Blizzard layouts, then fall back.
    """
    soup = BeautifulSoup(html, "lxml")

    candidates = [
        soup.find("main"),
        soup.find("div", {"class": "Layout-main"}),
        soup.find("div", {"class": "Article-body"}),
        soup.find("div", {"class": "article-body"}),
        soup.find("div", {"class": "content"}),
    ]

    main = next((c for c in candidates if c), soup)

    # Remove junk elements
    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_overwatch_patchnotes():
    print(f"Cleaning Overwatch patch notes from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        text = extract_main_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(text, encoding="utf-8")

        print(f"✔ Cleaned {slug} → {out_path}")

    print(f"\n✅ All Overwatch patch notes cleaned into → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_overwatch_patchnotes()
