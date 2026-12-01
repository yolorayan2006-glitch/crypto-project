from pathlib import Path
import pandas as pd

files = Path("data/raw").glob("crypto_*.csv")
df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)

df["timestamp_utc"] = pd.to_datetime(df["timestamp_utc"], utc=True)
df = df.sort_values(["asset", "timestamp_utc"]).drop_duplicates(subset=["asset", "timestamp_utc"])

df["price_change_pct"] = df.groupby("asset")["price_usd"].pct_change() * 100
df["ma_3d"] = df.groupby("asset")["price_usd"].transform(lambda s: s.rolling(3).mean())

out_dir = Path("data/processed")
out_dir.mkdir(parents=True, exist_ok=True)
df.to_csv(out_dir / "crypto_transformed.csv", index=False)

print("DONE:", df.shape)