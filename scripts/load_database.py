import pandas as pd
import sqlite3
import os
from sqlalchemy import create_engine, event

# Database location
DB_PATH = "bluestock_mf.db"
SCHEMA_PATH = "sql/schema.sql"

# Read SQL schema
with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    schema = file.read()

# Create database and tables
conn = sqlite3.connect(DB_PATH)
conn.executescript(schema)
conn.close()

# Create SQLAlchemy engine
engine = create_engine(f"sqlite:///{DB_PATH}")

# Enable foreign key checking
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    dbapi_connection.execute("PRAGMA foreign_keys=ON")


# Function to normalize dates
def clean_date(series):
    return pd.to_datetime(
        series, errors="coerce"
    ).dt.strftime("%Y-%m-%d")


# Load all cleaned CSV files
datasets = {
    "dim_fund": "fund_master.csv",
    "fact_nav": "nav_history.csv",
    "fact_transactions": "investor_transactions.csv",
    "fact_performance": "scheme_performance.csv",
    "fact_aum": "aum_by_fund_house.csv",
    "monthly_sip_inflows": "monthly_sip_inflows.csv",
    "category_inflows": "category_inflows.csv",
    "industry_folio_count": "industry_folio_count.csv",
    "portfolio_holdings": "portfolio_holdings.csv",
    "benchmark_indices": "benchmark_indices.csv"
}

dataframes = {}

for table, filename in datasets.items():
    path = os.path.join("data", "processed", filename)

    df = pd.read_csv(path)

    # Normalize date columns
    date_columns = {
        "fact_nav": ["date"],
        "fact_transactions": ["transaction_date"],
        "fact_aum": ["date"],
        "monthly_sip_inflows": ["month"],
        "category_inflows": ["month"],
        "industry_folio_count": ["month"],
        "portfolio_holdings": ["portfolio_date"],
        "benchmark_indices": ["date"]
    }

    for col in date_columns.get(table, []):
        df[col] = clean_date(df[col])

    dataframes[table] = df


# Generate Date Dimension
all_dates = set()

for table, df in dataframes.items():
    date_columns = {
        "fact_nav": ["date"],
        "fact_transactions": ["transaction_date"],
        "fact_aum": ["date"],
        "monthly_sip_inflows": ["month"],
        "category_inflows": ["month"],
        "industry_folio_count": ["month"],
        "portfolio_holdings": ["portfolio_date"],
        "benchmark_indices": ["date"]
    }

    for col in date_columns.get(table, []):
        all_dates.update(df[col].dropna().tolist())

# Include fund launch dates
fund_dates = pd.to_datetime(
    dataframes["dim_fund"]["launch_date"],
    errors="coerce"
).dt.strftime("%Y-%m-%d")

all_dates.update(fund_dates.dropna().tolist())

date_df = pd.DataFrame({
    "date": sorted(all_dates)
})

date_df["year"] = pd.to_datetime(date_df["date"]).dt.year
date_df["month"] = pd.to_datetime(date_df["date"]).dt.month
date_df["quarter"] = pd.to_datetime(date_df["date"]).dt.quarter
date_df["day"] = pd.to_datetime(date_df["date"]).dt.day


# Clear existing records so the script can be rerun
delete_order = [
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum",
    "monthly_sip_inflows",
    "category_inflows",
    "industry_folio_count",
    "portfolio_holdings",
    "benchmark_indices",
    "dim_fund",
    "dim_date"
]

with engine.begin() as connection:
    for table in delete_order:
        connection.exec_driver_sql(f"DELETE FROM {table}")


# Insert Date Dimension first
date_df.to_sql(
    "dim_date",
    engine,
    if_exists="append",
    index=False
)

# Insert Fund Dimension
dataframes["dim_fund"].to_sql(
    "dim_fund",
    engine,
    if_exists="append",
    index=False
)

# Insert remaining datasets
for table, df in dataframes.items():

    if table in ["dim_fund"]:
        continue

    df.to_sql(
        table,
        engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {table}: {len(df)} records")


# Verify database row counts
print("\nDATABASE LOADING COMPLETED!")

with engine.connect() as connection:

    for table in datasets:
        count = connection.exec_driver_sql(
            f"SELECT COUNT(*) FROM {table}"
        ).scalar()

        print(f"{table}: {count} records")

    date_count = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM dim_date"
    ).scalar()

    print(f"dim_date: {date_count} records")

engine.dispose()