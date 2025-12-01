from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "super_meat_boy" / "wiki"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "super_meat_boy" / "wiki"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_main_text(html: str) -> str:
    """
    Extract main content from Super Meat Boy Fandom wiki pages.
    """
    soup = BeautifulSoup(html, "lxml")

    # Fandom uses page-content for main area
    main = soup.find("div", {"class": "page-content"}) or soup

    # Remove junk
    for tag in main.find_all(["script", "style", "noscript", "footer"]):
        tag.decompose()
    for tag in main.find_all("span", {"class": "mw-editsection"}):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_super_meat_boy_pages():
    print(f"Cleaning pages from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        clean_text = extract_main_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(clean_text, encoding="utf-8")

        print(f"✔ Cleaned: {slug} → {out_path}")

    print(f"\n✅ All Super Meat Boy wiki pages cleaned into → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_super_meat_boy_pages()
