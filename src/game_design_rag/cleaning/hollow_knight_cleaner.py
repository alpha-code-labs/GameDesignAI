import os
from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "hollow_knight" / "wiki"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "hollow_knight" / "wiki"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)

def extract_main_text(html: str) -> str:
    """
    Extract the main readable content from Hollow Knight wiki HTML.
    """
    soup = BeautifulSoup(html, "lxml")

    # Most pages use <div class="mw-parser-output"> on hollowknight.wiki
    main = soup.find("div", {"class": "mw-parser-output"})
    if not main:
        main = soup  # fallback

    # Remove scripts, styles, tables of contents
    for tag in main.find_all(["script", "style", "noscript", "footer"]):
        tag.decompose()

    # Remove edit buttons, navigation elements
    for tag in main.find_all("span", {"class": "mw-editsection"}):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_hollow_knight_pages():
    """
    Reads all .html files from data/raw/hollow_knight/wiki/
    Cleans them → saves .txt to data/cleaned/hollow_knight/wiki/
    """
    print(f"Cleaning pages from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        clean_text = extract_main_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(clean_text, encoding="utf-8")

        print(f"✔ Cleaned: {slug} → {out_path}")


if __name__ == "__main__":
    clean_all_hollow_knight_pages()
