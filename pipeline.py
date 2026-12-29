from download import download_pageviews
from clean import clean_pageviews
from datetime import datetime, timedelta
from pathlib import Path

RAW_DIR = Path("raw")
OUTPUT_DIR = Path("output")

def run(start: datetime, hours: int):
    for i in range(hours):
        file_time = start + timedelta(hours=i)
        parquet_path = OUTPUT_DIR / file_time.strftime("pageviews-%Y%m%d-%H0000.parquet")

        if parquet_path.exists():
            print(f"{parquet_path.name} sudah ada, dilewati")
            continue

        raw_path = download_pageviews(file_time, RAW_DIR)
        clean_pageviews(raw_path, OUTPUT_DIR)
        raw_path.unlink()

if __name__ == "__main__":
    run(datetime(2026, 12, 21, 1), hours=48)

