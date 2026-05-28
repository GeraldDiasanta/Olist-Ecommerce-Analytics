import pandas as pd
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv(".env")
db_url = os.getenv("DATABASE_URL")

if not db_url:
    raise ValueError("Database URL not found. Check your .env file.")

print("Connecting to Supabase PostgreSQL...")

if db_url.startswith("postgresql://"):
    db_url = db_url.replace("postgresql://", "postgresql+psycopg2://")

engine = create_engine(db_url)
print("Connection successful!")

tables_to_upload = {
    "dim_products": "data/processed/dim_products.csv",
    "dim_customers": "data/processed/dim_customers.csv",
    "dim_sellers": "data/processed/dim_sellers.csv",
    "dim_geolocation": "data/processed/dim_geolocation.csv",
    "dim_reviews": "data/processed/dim_reviews.csv",
    "fact_orders": "data/processed/fact_orders.csv",
    "forecast_sales": "data/processed/forecast_sales.csv"
}

for table_name, file_path in tables_to_upload.items():
    print(f"Reading {file_path}...")
    df = pd.read_csv(file_path)

    print(f"Pushing '{table_name}' to the cloud ({len(df)} rows)...")
    df.to_sql(table_name, engine, if_exists='replace', index=False, chunksize=10000)

    print(f"Successfully uploaded: {table_name}\n")

print("Cloud Migration Complete! Your Star Schema is now live on Supabase.")