from ddgs import DDGS
from pathlib import Path
import requests
import time
from tqdm import tqdm

QUERIES = [
    "traffic congestion city",
    "urban traffic jam",
    "rush hour traffic city",
    "road traffic congestion",
    # NEW – wider variations
    "city traffic aerial view",
    "highway traffic jam",
    "bumper to bumper traffic",
    "gridlock traffic city",
    "traffic congestion philippines",
    "night traffic city",
    "traffic intersection congestion",
    "cars stuck in traffic city",
    "urban road congestion",
]


MAX_IMAGES = 300
SAVE_FOLDER = Path.cwd() / "images" / "traffic_duckduckgo"
SAVE_FOLDER.mkdir(parents=True, exist_ok=True)

TIMEOUT = 12
DELAY = 0.7

print(f"Starting DuckDuckGo image download → up to {MAX_IMAGES} images\n")

count = 0
skipped = 0
seen_urls = set()

with DDGS() as ddgs, tqdm(total=MAX_IMAGES, desc="Downloading", unit="img") as pbar:
    try:
        for query in QUERIES:
            if count >= MAX_IMAGES:
                break

            for result in ddgs.images(query, region="wt-wt", safesearch="off"):
                if count >= MAX_IMAGES:
                    break

                url = result.get("image")
                if not url or url in seen_urls:
                    continue

                seen_urls.add(url)

                try:
                    r = requests.get(url, timeout=TIMEOUT)
                    r.raise_for_status()

                    if (
                        "image" not in r.headers.get("content-type", "")
                        or len(r.content) < 3000
                    ):
                        skipped += 1
                        continue

                    ext = url.split(".")[-1].lower().split("?")[0]
                    if ext not in {"jpg", "jpeg", "png", "gif", "webp"}:
                        ext = "jpg"

                    filename = f"traffic_{count+1:04d}.{ext}"
                    (SAVE_FOLDER / filename).write_bytes(r.content)

                    count += 1
                    pbar.update(1)
                    time.sleep(DELAY)

                except Exception:
                    skipped += 1
                    continue

    except Exception as e:
        print(f"\nSearch interrupted: {e}")

print("\nDone!")
print(f" Saved: {count} images")
print(f" Skipped: {skipped}")
print(f" Folder: {SAVE_FOLDER}")
