from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "terraria" / "wiki"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "terraria" / "wiki"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_main_text(html: str) -> str:
    """
    Extract main readable content from Terraria wiki HTML.
    """
    soup = BeautifulSoup(html, "lxml")

    # Terraria wiki is also a MediaWiki → mw-parser-output
    main = soup.find("div", {"class": "mw-parser-output"}) or soup

    for tag in main.find_all(["script", "style", "noscript", "footer"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_terraria_pages():
    print(f"Cleaning Terraria wiki pages from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        clean_text = extract_main_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(clean_text, encoding="utf-8")

        print(f"✔ Cleaned: {slug} → {out_path}")

    print(f"\n✅ All cleaned Terraria wiki pages stored in → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_terraria_pages()
