import gzip
import pandas as pd
import sys
from collections import Counter
from pathlib import Path

NON_ARTICLE_PREFIXES = (
    "Istimewa:", "Berkas:", "Kategori:", "Templat:", "Wikipedia:",
    "Pengguna:", "Pembicaraan:", "Pembicaraan_", "Bantuan:",
    "Portal:", "Modul:", "Special:", "File:",
)

def clean_pageviews(input_path: Path, output_dir: Path) -> Path:
    pageviews = Counter()
    malformed_lines = 0
    discarded_indo_lines = 0

    with gzip.open(input_path, "rt", encoding="utf-8") as data:
        for line in data:
            parts = line.split()
            if len(parts) !=4:
                malformed_lines += 1
                continue

            project, title, views, _ = parts
            if project not in ("id", "id.m"):
                continue
            if (title == "Halaman_Utama" 
            or title.startswith(NON_ARTICLE_PREFIXES) 
            or title == "-"):
                discarded_indo_lines += 1
                continue

            pageviews[title] += int(views)
    timestamp_text = input_path.name.removeprefix("pageviews-").removesuffix(".gz")
    df = pd.DataFrame(pageviews.items(), columns=["judul", "jumlah_dilihat"])
    df["waktu_utc"] = (
        pd.to_datetime(timestamp_text, format="%Y%m%d-%H%M%S", utc=True) - pd.Timedelta(hours=1)
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / input_path.name.replace(".gz", ".parquet")
    df.to_parquet(output_path, index=False)

    print(f"Jumlah judul unik: {len(pageviews)}")
    for title, views in pageviews.most_common(10):
        print(title, views)
    print(f"Jumlah baris Indonesia yang dibuang: {discarded_indo_lines}")
    print(f"Jumlah baris rusak: {malformed_lines}")

    return output_path

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage python clean.py <input.gz>")

    clean_pageviews(Path(sys.argv[1]), Path("output"))