from pathlib import Path
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values


CSV_PATH = Path("data/processed/crypto_transformed.csv")


DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "postgres",
    "user": "postgres",
    "password": "rayan1973",
}

TABLE_NAME = "crypto_prices"

CREATE_TABLE_SQL = f"""
CREATE TABLE IF NOT EXISTS crypto_prices (
    timestamp_ms BIGINT,
    price_usd DOUBLE PRECISION,
    timestamp_utc TIMESTAMPTZ,
    asset TEXT,
    price_change_pct DOUBLE PRECISION,
    ma_3d DOUBLE PRECISION,
    PRIMARY KEY (timestamp_utc, asset)
);
"""


COLUMNS = [
    "timestamp_ms",
    "price_usd",
    "timestamp_utc",
    "asset",
    "price_change_pct",
    "ma_3d",

]


UPDATE_SQL = f"""
INSERT INTO {TABLE_NAME} ({", ".join(COLUMNS)})
VALUES %s
ON CONFLICT (asset,timestamp_utc) DO UPDATE SET
     timestamp_ms= EXCLUDED.timestamp_ms,
      price_usd = EXCLUDED.price_usd,
   price_change_pct = EXCLUDED.price_change_pct,
    ma_3d = EXCLUDED.ma_3d;
"""


def main() -> None:
    df = pd.read_csv(CSV_PATH)
    df = df.where(pd.notna(df), None)

    rows = list(df[COLUMNS].itertuples(index=False, name=None))

    conn = psycopg2.connect(**DB_CONFIG)
    with conn, conn.cursor() as cur:
        cur.execute(CREATE_TABLE_SQL)
        execute_values(cur, UPDATE_SQL, rows)
    conn.close()

    print(f"LOADED {len(rows)} ROWS INTO {TABLE_NAME}")


if __name__ == "__main__":
    main()


