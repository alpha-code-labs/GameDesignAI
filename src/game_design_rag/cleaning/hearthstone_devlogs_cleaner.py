from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "hearthstone" / "devlogs"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "hearthstone" / "devlogs"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_article_text(html: str) -> str:
    """
    Try to grab main article content from typical blogs / mags.
    """
    soup = BeautifulSoup(html, "lxml")

    candidates = [
        soup.find("article"),
        soup.find("div", {"class": "post-content"}),
        soup.find("div", {"class": "entry-content"}),
        soup.find("div", {"class": "content"}),
        soup.find("div", {"id": "content"}),
        soup.find("main"),
    ]
    main = next((c for c in candidates if c), soup)

    # Strip junk
    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_hearthstone_devlogs():
    print(f"Cleaning Hearthstone devlogs from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        text = extract_article_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(text, encoding="utf-8")

        print(f"✔ Cleaned {slug} → {out_path}")

    print(f"\n✅ All Hearthstone devlogs cleaned into → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_hearthstone_devlogs()
