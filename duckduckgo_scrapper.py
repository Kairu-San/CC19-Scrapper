# Changed code for more images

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

MAX_IMAGES = 100
SAVE_FOLDER = Path.cwd() / "images" / "traffic_duckduckgo_100"
SAVE_FOLDER.mkdir(parents=True, exist_ok=True)

TIMEOUT = 12
DELAY = 0.5

print(f"Starting DuckDuckGo image download → up to {MAX_IMAGES} images\n")

count = 0
skipped = 0
seen_urls = set()

# Added MIME map to allow more file types beyond jpg/png
mime_map = {
    "image/jpeg": "jpg",
    "image/jpg": "jpg",
    "image/png": "png",
    "image/gif": "gif",
    "image/webp": "webp",
    "image/bmp": "bmp",
    "image/tiff": "tiff",
    "image/svg+xml": "svg",
    "image/heic": "heic",
    "image/heif": "heif",
}

with DDGS() as ddgs, tqdm(total=MAX_IMAGES, desc="Downloading", unit="img") as pbar:
    try:
        for query in QUERIES:
            if count >= MAX_IMAGES:
                break

            # Added max_results parameter to limit images per query
            for result in ddgs.images(
                query,
                region="wt-wt",
                safesearch="off",
                max_results=100
            ):
                if count >= MAX_IMAGES:
                    break

                url = result.get("image")
                if not url or url in seen_urls:
                    continue

                seen_urls.add(url)

                try:
                    r = requests.get(url, timeout=TIMEOUT)
                    r.raise_for_status()

                    # Added MIME check to accept more types
                    content_type = r.headers.get("content-type", "").lower()
                    if not content_type.startswith("image/"):
                        skipped += 1
                        continue

                    if len(r.content) < 1000:
                        skipped += 1
                        continue

                    # Added logic to select extension based on MIME type
                    ext = mime_map.get(content_type.split(";")[0], "img")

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
