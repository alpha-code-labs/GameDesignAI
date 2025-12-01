from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "elden_ring" / "wiki"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "elden_ring" / "wiki"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_main_text(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    # Common main-content containers (Wikipedia + Fextralife)
    candidates = [
        soup.find("main"),
        soup.find("article"),
        soup.find("div", {"id": "wiki-content-block"}),
        soup.find("div", {"id": "wiki-content"}),
        soup.find("div", {"id": "content"}),
        soup.find("div", {"class": "mw-parser-output"}),
    ]
    main = next((c for c in candidates if c), soup)

    # Strip junk
    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header"]):
        tag.decompose()

    # Remove edit-section cruft if present
    for tag in main.find_all("span", {"class": "mw-editsection"}):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_elden_ring_pages():
    print(f"Cleaning Elden Ring wiki from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        clean_text = extract_main_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(clean_text, encoding="utf-8")

        print(f"✔ Cleaned: {slug} → {out_path}")

    print(f"\n✅ All Elden Ring wiki pages cleaned → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_elden_ring_pages()
