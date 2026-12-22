import pandas as pd
import os

# Load dataset
input_file = "data/raw/06_industry_folio_count.csv"
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Numeric columns
numeric_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove invalid records
df = df.dropna(
    subset=["month"] + numeric_columns
)

# Keep positive folio counts
for col in numeric_columns:
    df = df[df[col] > 0]

# Remove duplicate months
df = df.drop_duplicates(subset=["month"])

# Sort by month
df = df.sort_values("month").reset_index(drop=True)

# Validate total against category sum
df["category_total"] = (
    df["equity_folios_crore"]
    + df["debt_folios_crore"]
    + df["hybrid_folios_crore"]
    + df["others_folios_crore"]
)

df["difference"] = (
    df["total_folios_crore"] - df["category_total"]
)

print("\nFolio count reconciliation:")
print(df["difference"].describe())

# Remove temporary columns
df = df.drop(columns=["category_total", "difference"])

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/industry_folio_count.csv"
df.to_csv(output_file, index=False)

print("\nINDUSTRY FOLIO CLEANING COMPLETED!")
print("Final shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("\nSaved:", output_file)