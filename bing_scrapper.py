from icrawler.builtin import BingImageCrawler
from pathlib import Path
import os

BASE_DIR = Path.cwd() / "images"
TRAFFIC_DIR = BASE_DIR / "traffic_bing"

os.makedirs(TRAFFIC_DIR, exist_ok=True)

traffic_crawler = BingImageCrawler(
    downloader_threads=4,
    storage={"root_dir": str(TRAFFIC_DIR)}
)

traffic_crawler.crawl(
    keyword="traffic",
    max_num=100,
    file_idx_offset="auto"
)

print("Done! Images saved in:", BASE_DIR)
