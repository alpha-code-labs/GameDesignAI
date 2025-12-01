from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parents[3]

RAW_DIR = BASE_DIR / "data" / "raw" / "minecraft" / "patch_notes"
CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "minecraft" / "patch_notes"
CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def extract_main_text(html: str) -> str:
    """
    Generic article extractor that works reasonably well for:
    - minecraft.net articles
    - feedback.minecraft.net changelog index pages
    - minecraft.fandom.com wiki pages
    """
    soup = BeautifulSoup(html, "lxml")

    # Try common article/content containers
    candidates = [
        soup.find("main"),
        soup.find("article"),
        soup.find("div", {"class": "article-body"}),
        soup.find("div", {"class": "mw-parser-output"}),
        soup.find("div", {"id": "content"}),
    ]

    main = next((c for c in candidates if c), soup)

    # Strip obvious junk
    for tag in main.find_all(["script", "style", "noscript", "footer", "nav", "header", "aside"]):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    return text


def clean_all_minecraft_patchnotes():
    print(f"Cleaning Minecraft patch notes from: {RAW_DIR}")

    for file in RAW_DIR.glob("*.html"):
        slug = file.stem
        html = file.read_text(encoding="utf-8", errors="ignore")

        text = extract_main_text(html)

        out_path = CLEAN_DIR / f"{slug}.txt"
        out_path.write_text(text, encoding="utf-8")

        print(f"✔ Cleaned {slug} → {out_path}")

    print(f"\n✅ All Minecraft patch-note sources cleaned → {CLEAN_DIR}")


if __name__ == "__main__":
    clean_all_minecraft_patchnotes()
