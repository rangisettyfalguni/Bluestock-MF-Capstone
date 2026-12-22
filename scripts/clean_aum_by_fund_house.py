import pandas as pd
import os

# Load original dataset
input_file = "data/raw/03_aum_by_fund_house.csv"
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Convert date
df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "aum_lakh_crore",
    "aum_crore",
    "num_schemes"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove invalid records
df = df.dropna(
    subset=[
        "date",
        "fund_house",
        "aum_lakh_crore",
        "aum_crore",
        "num_schemes"
    ]
)

# Remove extra spaces from fund house names
df["fund_house"] = df["fund_house"].str.strip()

# Validate positive values
df = df[
    (df["aum_lakh_crore"] > 0) &
    (df["aum_crore"] > 0) &
    (df["num_schemes"] > 0)
]

# Check AUM consistency
df["calculated_aum_crore"] = (
    df["aum_lakh_crore"] * 100000
)

df["aum_difference"] = (
    df["aum_crore"] - df["calculated_aum_crore"]
)

print("\nAUM consistency differences:")
print(df["aum_difference"].describe())

# Remove duplicate records
df = df.drop_duplicates(
    subset=["date", "fund_house"]
)

# Remove temporary validation columns
df = df.drop(
    columns=["calculated_aum_crore", "aum_difference"]
)

# Sort records
df = df.sort_values(
    by=["date", "fund_house"]
).reset_index(drop=True)

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/aum_by_fund_house.csv"

df.to_csv(output_file, index=False)

print("\nAUM CLEANING COMPLETED!")
print("Final shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate records:", df.duplicated().sum())
print("\nCleaned file saved:", output_file)