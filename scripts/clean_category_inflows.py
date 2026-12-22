import pandas as pd
import os

# Load dataset
input_file = "data/raw/05_category_inflows.csv"
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Convert net inflow to numeric
df["net_inflow_crore"] = pd.to_numeric(
    df["net_inflow_crore"], errors="coerce"
)

# Clean category names
df["category"] = (
    df["category"]
    .astype("string")
    .str.strip()
)

# Remove invalid records
df = df.dropna(
    subset=["month", "category", "net_inflow_crore"]
)

# Remove duplicate month-category combinations
df = df.drop_duplicates(
    subset=["month", "category"]
)

# Sort records
df = df.sort_values(
    by=["month", "category"]
).reset_index(drop=True)

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/category_inflows.csv"
df.to_csv(output_file, index=False)

# Display results
print("\nCATEGORY INFLOWS CLEANING COMPLETED!")
print("Final shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nUnique categories:", df["category"].nunique())

print("\nDuplicate records:", df.duplicated().sum())

print("\nCleaned file saved:", output_file)