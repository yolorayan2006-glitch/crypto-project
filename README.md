# Crypto ETL & Power BI

End-to-end ETL pipeline extracting crypto data, transforming it in Python, loading into PostgreSQL, and visualizing in Power BI.

## Pipeline
API -> fetch_crypto.py -> transform_crypto.py -> load_crypto.py -> crypto_dashboard.pbix

## Files
- fetch_crypto.py: Extracts market data from API
- transform_crypto.py: Cleans and transforms data
- load_crypto.py:  Loads transformed data into PostgreSQL

- crypto_dashboard.pbix: Power BI dashboard
- requirements.txt: Python dependencies
- .env.example: Environment template

## Setup
1. pip install -r requirements.txt
2. Copy .env.example to .env and set values
3. Run fetch_crypto.py, transform_crypto.py, load_crypto.py
4. Refresh crypto_dashboard.pbix in Power BI
