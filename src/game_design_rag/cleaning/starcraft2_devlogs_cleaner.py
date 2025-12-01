from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "starcraft_2" / "devlogs"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "starcraft_2" / "devlogs"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_article_text(html: str) -> str:
    """
    Try to grab the main article content from common blog/article layouts.
    Falls back to the whole page if we can't detect it.
    """
    soup = BeautifulSoup(html, "lxml")

    candidates = [
        soup.find("article"),
        soup.find("div", {"class": "post-content"}),
        soup.find("div", {"class": "entry-content"}),
        soup.find("div", {"class": "article-body"}),
        soup.find("main"),
    ]

    main = None
    for c in candidates:
        if c:
            main = c
            break

    if not main:
        main = soup

    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_devlogs():
    print(f"Cleaning SC2 devlogs from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        text = extract_article_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(text, encoding="utf-8")

        print(f"✔ Cleaned {slug} → {out_path}")

    print(f"\n✅ All SC2 devlogs cleaned into → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_devlogs()
