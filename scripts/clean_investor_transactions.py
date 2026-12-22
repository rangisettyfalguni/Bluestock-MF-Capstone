import pandas as pd
import os

# Step 1: Load original dataset
input_file = "data/raw/08_investor_transactions.csv"
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Step 2: Fix transaction date format
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

# Step 3: Standardise transaction types
df["transaction_type"] = (
    df["transaction_type"]
    .astype("string")
    .str.strip()
    .str.upper()
    .replace({
        "LUMPSUM": "Lumpsum",
        "SIP": "SIP",
        "REDEMPTION": "Redemption"
    })
)

# Step 4: Convert transaction amount to numeric
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"], errors="coerce"
)

# Step 5: Standardise KYC status
df["kyc_status"] = (
    df["kyc_status"]
    .astype("string")
    .str.strip()
    .str.title()
)

# Step 6: Remove records with invalid dates or amounts
df = df.dropna(
    subset=["transaction_date", "amount_inr"]
)

# Step 7: Keep only positive transaction amounts
df = df[df["amount_inr"] > 0]

# Step 8: Check valid transaction types
valid_types = ["SIP", "Lumpsum", "Redemption"]

invalid_types = df[
    ~df["transaction_type"].isin(valid_types)
]

print("\nInvalid transaction types:", len(invalid_types))

df = df[df["transaction_type"].isin(valid_types)]

# Step 9: Check KYC status values
valid_kyc = ["Verified", "Pending"]

invalid_kyc = df[
    ~df["kyc_status"].isin(valid_kyc)
]

print("Invalid KYC status records:", len(invalid_kyc))

# Step 10: Remove duplicate records
df = df.drop_duplicates()

# Step 11: Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/investor_transactions.csv"

df.to_csv(output_file, index=False)

# Step 12: Display results
print("\nINVESTOR TRANSACTIONS CLEANING COMPLETED!")

print("Final shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nTransaction types:")
print(df["transaction_type"].value_counts())

print("\nKYC status:")
print(df["kyc_status"].value_counts())

print("\nDuplicate records:", df.duplicated().sum())

print("\nInvalid amounts:", (df["amount_inr"] <= 0).sum())

print("\nCleaned file saved at:", output_file)