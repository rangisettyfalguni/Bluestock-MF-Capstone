import pandas as pd
import os

# Step 1: Load original NAV dataset
input_file = "data/raw/02_nav_history.csv"

df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Step 2: Convert date into datetime format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Step 3: Convert NAV into numeric format
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# Step 4: Remove invalid dates and missing AMFI codes
df = df.dropna(subset=["amfi_code", "date"])

# Step 5: Sort by AMFI code and date
df = df.sort_values(
    by=["amfi_code", "date"]
).reset_index(drop=True)

# Step 6: Forward-fill missing NAV values within each fund
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Step 7: Remove duplicate records
df = df.drop_duplicates(
    subset=["amfi_code", "date"]
)

# Step 8: Remove invalid NAV values
df = df[df["nav"] > 0]

# Step 9: Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/nav_history.csv"

df.to_csv(output_file, index=False)

# Step 10: Display cleaning results
print("\nNAV CLEANING COMPLETED!")

print("Final shape:", df.shape)

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("\nInvalid NAV values:", (df["nav"] <= 0).sum())

print("\nCleaned file saved at:", output_file)