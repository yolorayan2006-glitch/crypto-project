from pathlib import Path
import pandas as pd
import requests
import time

COINS ={
"bitcoin":"BTC",
"solana":"SOL",
"ethereum":"ETH",
}


for idx, (coin_id, symbol) in enumerate(COINS.items()):
    if idx > 0:
        time.sleep(2)




url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
params = {"vs_currency": "usd", "days": "7", "interval": "daily"}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()
raw_data = response.json()

df = pd.DataFrame(raw_data["prices"])
df.columns = ["timestamp_ms", "price_usd"]
df["timestamp_utc"] = pd.to_datetime(df["timestamp_ms"], unit="ms", utc=True)
df["asset"] = symbol

output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)
df.to_csv(output_dir / f"crypto_{symbol.lower()}.csv", index=False)
print("SAVED:", df.shape)
