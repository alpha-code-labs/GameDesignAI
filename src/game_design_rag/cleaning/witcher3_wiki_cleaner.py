from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "witcher_3" / "wiki"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "witcher_3" / "wiki"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_main_text(html: str) -> str:
    """
    Extract main readable content from Witcher 3 wiki HTML (Fandom).
    """
    soup = BeautifulSoup(html, "lxml")

    # Fandom usually uses this container:
    main = soup.find("div", {"class": "mw-parser-output"})
    if not main:
        main = soup.find("div", {"class": "page-content"}) or soup

    # Remove scripts, styles, etc.
    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    # Remove edit sections if present
    for tag in main.find_all("span", {"class": "mw-editsection"}):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_witcher3_pages():
    """
    Reads all .html files from data/raw/witcher_3/wiki/
    Cleans them → saves .txt to data/cleaned/witcher_3/wiki/
    """
    print(f"Cleaning Witcher 3 wiki pages from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        clean_text = extract_main_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(clean_text, encoding="utf-8")

        print(f"✔ Cleaned: {slug} → {out_path}")

    print(f"\n✅ All cleaned Witcher 3 wiki pages stored in → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_witcher3_pages()
