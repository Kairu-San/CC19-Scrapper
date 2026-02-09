# Changed code for more images

from icrawler.builtin import BingImageCrawler
from pathlib import Path
import os
import time

BASE_DIR = Path.cwd() / "images"
TRAFFIC_DIR = BASE_DIR / "traffic_bing_300" / "traffic_bing_200"
os.makedirs(TRAFFIC_DIR, exist_ok=True)

# List of more specific traffic-related search keywords
KEYWORDS = [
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

MAX_IMAGES = 200

crawler = BingImageCrawler(
    downloader_threads=4,
    storage={"root_dir": str(TRAFFIC_DIR)}
)

# Loop through keywords to fill up to MAX_IMAGES
def count_images(folder):
    return len([f for f in folder.iterdir() if f.is_file()])

downloaded = count_images(TRAFFIC_DIR)

for keyword in KEYWORDS:
    if downloaded >= MAX_IMAGES:
        break

    remaining = MAX_IMAGES - downloaded
    print(f"Downloading images for: {keyword} (remaining: {remaining})")

    crawler.crawl(
        keyword=keyword,
        max_num=remaining,
        file_idx_offset="auto"
    )

    time.sleep(1)  # let filesystem update
    downloaded = count_images(TRAFFIC_DIR)

print(f"Done! Total images saved: {downloaded}")
print("Images saved in:", TRAFFIC_DIR)
