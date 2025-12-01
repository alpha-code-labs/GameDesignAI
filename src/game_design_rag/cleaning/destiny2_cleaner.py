from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "destiny_2" / "wiki"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "destiny_2" / "wiki"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_main_text(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    # MediaWiki-style content area on Destinypedia
    main = (
        soup.find("div", {"class": "mw-parser-output"})
        or soup.find("div", {"id": "content"})
        or soup
    )

    # Remove obvious junk
    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    # Remove edit section links if present
    for tag in main.find_all("span", {"class": "mw-editsection"}):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_destiny2_pages():
    print(f"Cleaning Destiny 2 wiki from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        clean_text = extract_main_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(clean_text, encoding="utf-8")

        print(f"✔ Cleaned: {slug} → {out_path}")

    print(f"\n✅ All Destiny 2 wiki pages cleaned → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_destiny2_pages()
