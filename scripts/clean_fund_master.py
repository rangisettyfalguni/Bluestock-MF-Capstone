import pandas as pd
import os

# Load dataset
input_file = "data/raw/01_fund_master.csv"
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Convert launch date
df["launch_date"] = pd.to_datetime(
    df["launch_date"], errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "amfi_code",
    "expense_ratio_pct",
    "exit_load_pct",
    "min_sip_amount",
    "min_lumpsum_amount"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Clean text columns
text_columns = [
    "fund_house",
    "scheme_name",
    "category",
    "sub_category",
    "plan",
    "benchmark",
    "fund_manager",
    "risk_category",
    "sebi_category_code"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# Remove records with missing essential values
df = df.dropna(
    subset=[
        "amfi_code",
        "fund_house",
        "scheme_name",
        "category",
        "launch_date"
    ]
)

# Validate numeric values
df = df[
    (df["amfi_code"] > 0) &
    (df["expense_ratio_pct"] >= 0) &
    (df["exit_load_pct"] >= 0) &
    (df["min_sip_amount"] > 0) &
    (df["min_lumpsum_amount"] > 0)
]

# Validate categories
valid_categories = ["Equity", "Debt"]

df = df[
    df["category"].isin(valid_categories)
]

# Remove duplicate AMFI codes
df = df.drop_duplicates(subset=["amfi_code"])

# Sort by fund house
df = df.sort_values(
    by=["fund_house", "scheme_name"]
).reset_index(drop=True)

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/fund_master.csv"
df.to_csv(output_file, index=False)

print("\nFUND MASTER CLEANING COMPLETED!")
print("Final shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate AMFI codes:",
      df["amfi_code"].duplicated().sum())

print("\nFund houses:", df["fund_house"].nunique())

print("\nCategories:")
print(df["category"].value_counts())

print("\nSaved:", output_file)