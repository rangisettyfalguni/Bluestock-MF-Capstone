import pandas as pd
import os

# Load dataset
input_file = "data/raw/09_portfolio_holdings.csv"
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Convert date
df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"], errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "amfi_code",
    "weight_pct",
    "market_value_cr",
    "current_price_inr"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Clean text columns
text_columns = [
    "stock_symbol",
    "stock_name",
    "sector"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# Remove invalid records
df = df.dropna(
    subset=[
        "amfi_code",
        "stock_symbol",
        "stock_name",
        "sector",
        "weight_pct",
        "market_value_cr",
        "current_price_inr",
        "portfolio_date"
    ]
)

# Validate values
df = df[
    (df["weight_pct"] > 0) &
    (df["weight_pct"] <= 100) &
    (df["market_value_cr"] > 0) &
    (df["current_price_inr"] > 0)
]

# Remove duplicate fund-stock-date combinations
df = df.drop_duplicates(
    subset=["amfi_code", "stock_symbol", "portfolio_date"]
)

# Sort records
df = df.sort_values(
    by=["amfi_code", "portfolio_date", "stock_symbol"]
).reset_index(drop=True)

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/portfolio_holdings.csv"
df.to_csv(output_file, index=False)

print("\nPORTFOLIO HOLDINGS CLEANING COMPLETED!")
print("Final shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("\nInvalid weights:", 
      ((df["weight_pct"] <= 0) | (df["weight_pct"] > 100)).sum())

print("\nCleaned file saved:", output_file)