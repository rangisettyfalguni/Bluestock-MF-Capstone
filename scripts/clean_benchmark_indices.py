import pandas as pd
import os

# Load dataset
input_file = "data/raw/10_benchmark_indices.csv"
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Convert date column
df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

# Convert closing value to numeric
df["close_value"] = pd.to_numeric(
    df["close_value"], errors="coerce"
)

# Clean index names
df["index_name"] = (
    df["index_name"]
    .astype("string")
    .str.strip()
)

# Remove invalid records
df = df.dropna(
    subset=["date", "index_name", "close_value"]
)

# Keep only positive closing values
df = df[df["close_value"] > 0]

# Remove duplicate date-index combinations
df = df.drop_duplicates(
    subset=["date", "index_name"]
)

# Sort records
df = df.sort_values(
    by=["index_name", "date"]
).reset_index(drop=True)

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/benchmark_indices.csv"

df.to_csv(output_file, index=False)

# Display results
print("\nBENCHMARK INDICES CLEANING COMPLETED!")
print("Final shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:",
      df.duplicated().sum())

print("\nUnique indices:",
      df["index_name"].nunique())

print("\nInvalid closing values:",
      (df["close_value"] <= 0).sum())

print("\nSaved:", output_file)