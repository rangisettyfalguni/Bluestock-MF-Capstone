import pandas as pd
import os

# Load dataset
input_file = "data/raw/04_monthly_sip_inflows.csv"
df = pd.read_csv(input_file)

print("Original shape:", df.shape)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows with invalid month
df = df.dropna(subset=["month"])

# Sort by month
df = df.sort_values("month")

# Remove duplicate records
df = df.drop_duplicates(subset=["month"])

# Validate positive values in main SIP columns
positive_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore"
]

for col in positive_columns:
    df = df[df[col] > 0]

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/monthly_sip_inflows.csv"
df.to_csv(output_file, index=False)

print("\nMONTHLY SIP CLEANING COMPLETED!")
print("Final shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate records:", df.duplicated().sum())
print("\nSaved:", output_file)