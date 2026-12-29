from pathlib import Path
import pandas as pd

files = sorted(Path("output").glob("*.parquet"))
df = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)
tanggal = df["waktu_utc"].dt.strftime("%Y-%m-%d")
df = df[tanggal.isin(["2026-12-21", "2026-12-22"])]
df.to_parquet("pageviews_20261221_22.parquet", index=False)

print(len(files), "file,", len(df), "baris")
print(df["waktu_utc"].min(), "s.d.", df["waktu_utc"].max())