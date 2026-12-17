import pandas as pd

# Load fund master dataset
df = pd.read_csv("data/raw/01_fund_master.csv")

print("FUND MASTER EXPLORATION")
print("=" * 50)

print("\nTOTAL RECORDS:", len(df))

print("\nUNIQUE FUND HOUSES:")
print(df["fund_house"].unique())

print("\nUNIQUE CATEGORIES:")
print(df["category"].unique())

print("\nUNIQUE SUB-CATEGORIES:")
print(df["sub_category"].unique())

print("\nUNIQUE RISK GRADES:")
print(df["risk_category"].unique())

print("\nUNIQUE AMFI CODES:")
print(df["amfi_code"].nunique())

print("\nFUND MASTER ANALYSIS COMPLETED!")