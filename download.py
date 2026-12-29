from datetime import datetime
from pathlib import Path

import requests
import time

HEADERS = {"User-Agent": "wiki-pageviews-learning/0.1 (https://github.com/frope25)"}

def download_pageviews(file_time: datetime, raw_dir: Path) -> Path:
    filename = file_time.strftime("pageviews-%Y%m%d-%H0000.gz")
    url = (
        "https://dumps.wikimedia.org/other/pageviews/"
        f"{file_time:%Y}/{file_time:%Y-%m}/{filename}"
    )

    raw_dir.mkdir(parents=True, exist_ok=True)
    final_path = raw_dir / filename
    if final_path.exists():
        print(f"{filename} sudah ada, dilewati")
        return final_path

    temp_path = final_path.with_name(final_path.name + ".part")
    for attempt in range(1, 5):
        try:
            with requests.get(url, headers=HEADERS, stream=True, timeout=60) as response:
                response.raise_for_status()
                with temp_path.open("wb") as file:
                    for chunk in response.iter_content(chunk_size=1024 * 1024):
                        file.write(chunk)
            break
        except (requests.ConnectionError, requests.Timeout,
                requests.exceptions.ChunkedEncodingError, requests.HTTPError) as exc:
            status = getattr(exc.response, "status_code", None)
            permanen = isinstance(exc, requests.HTTPError) and status not in {429, 500, 502, 503, 504}
            if permanen or attempt == 4:
                raise
            jeda = 5 * 2 ** (attempt - 1)
            print(f"{filename}: percobaan {attempt} gagal, coba lagi {jeda} detik")
            time.sleep(jeda)

    temp_path.rename(final_path)
    print(f"{filename} selesai diunduh")
    return final_path

if __name__ == "__main__":
    download_pageviews(datetime(2026, 12, 20 ,16), Path("raw"))