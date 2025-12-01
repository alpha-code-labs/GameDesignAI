import time
import re
import requests
from pathlib import Path
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = BASE_DIR / "data" / "raw" / "minecraft" / "devlogs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GameDesignRAGBot/0.1; +https://example.com)"
}

# Curated Minecraft design / analysis / dev-voice articles
DEVLOG_URLS = [
    # Core game design pillars & analysis
    "https://gamedesignskills.com/game-design/minecraft/",
    "https://gamingdesignart.weebly.com/home/minecraft-analysis",

    # Visual design & map design / player psychology
    "https://medium.com/%40iam.william.schmidt_54680/minecrafts-visual-design-and-its-role-in-the-game-s-success-142f45dff140",
    "https://blogs.keystonebuilds.net/why-visuals-matter/",

    # Procedural generation & world structure
    "https://www.linkedin.com/pulse/science-behind-minecrafts-world-generation-apoorv-garg-xp8mc",
    "https://www.linkedin.com/pulse/minecraft-level-design-tool-personal-project-justin-marques-qn2fe",

    # Notch dev thoughts archive (modes, design philosophy)
    "https://blog.omniarchive.uk/",
]


def slugify(url: str) -> str:
    """
    Turn a URL into a safe filename slug.
    """
    path = url.split("://", 1)[-1]
    path = path.rstrip("/")
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", path)
    return slug.strip("_").lower()


def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=25)
    resp.raise_for_status()
    return resp.text


def save_html(slug: str, html: str) -> Path:
    path = OUT_DIR / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return path


def scrape_minecraft_devlogs():
    print(f"📌 Scraping {len(DEVLOG_URLS)} devlogs/design posts for Minecraft...")
    for url in tqdm(DEVLOG_URLS, desc="Minecraft devlogs/design posts"):
        slug = slugify(url)
        try:
            html = fetch(url)
            out_path = save_html(slug, html)
            print(f"✔ Saved {url} → {out_path.name}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
        time.sleep(1.0)

    print(f"\n✅ All Minecraft devlogs/design posts saved in → {OUT_DIR}")


if __name__ == "__main__":
    scrape_minecraft_devlogs()
