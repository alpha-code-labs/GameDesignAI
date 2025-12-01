from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "starcraft_2" / "patch_notes"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "starcraft_2" / "patch_notes"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_blizzard_article(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    # Try common Blizzard layouts
    candidates = [
        soup.find("div", {"class": "Article-body"}),
        soup.find("div", {"class": "article-body"}),
        soup.find("main"),
    ]
    main = next((c for c in candidates if c), soup)

    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    return main.get_text(separator="\n", strip=True)


def extract_liquipedia_article(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    main = soup.find("div", {"class": "mw-parser-output"}) or soup

    for tag in main.find_all(["script", "style", "noscript"]):
        tag.decompose()

    return main.get_text(separator="\n", strip=True)


def clean_starcraft2_patch_notes():
    print(f"Cleaning SC2 patch notes from: {RAW_DIR}")

    # Blizzard patch articles
    for file in RAW_DIR.glob("blizzard_patch_*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")
        text = extract_blizzard_article(html)

        out = CLEAN_DIR / f"{slug}.txt"
        out.write_text(text, encoding="utf-8")
        print(f"✔ Cleaned Blizzard patch → {out.name}")

    # Liquipedia overview / balance pages
    for file in RAW_DIR.glob("liquipedia_*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")
        text = extract_liquipedia_article(html)

        out = CLEAN_DIR / f"{slug}.txt"
        out.write_text(text, encoding="utf-8")
        print(f"✔ Cleaned Liquipedia page → {out.name}")

    print(f"\n✅ Cleaned SC2 patch notes stored in → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_starcraft2_patch_notes()
