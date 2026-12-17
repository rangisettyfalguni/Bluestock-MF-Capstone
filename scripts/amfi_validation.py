import pandas as pd

# Load datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Get unique AMFI codes
fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

# Find missing codes
missing_codes = fund_codes - nav_codes

print("=" * 50)
print("AMFI CODE VALIDATION")
print("=" * 50)

print("\nTotal Fund Master Codes:", len(fund_codes))
print("Total NAV History Codes:", len(nav_codes))

print("\nMatching Codes:", len(fund_codes & nav_codes))
print("Missing Codes:", len(missing_codes))

if missing_codes:
    print("\nCodes missing from NAV History:")
    print(missing_codes)
else:
    print("\nSUCCESS: All AMFI codes exist in NAV History!")

print("\nDATA QUALITY SUMMARY")
print("-" * 50)
print("Fund Master Records:", len(fund_master))
print("NAV History Records:", len(nav_history))
print("Duplicate Fund Master Rows:", fund_master.duplicated().sum())
print("Duplicate NAV History Rows:", nav_history.duplicated().sum())
print("Missing Fund Master Values:", fund_master.isnull().sum().sum())
print("Missing NAV History Values:", nav_history.isnull().sum().sum())

print("\nVALIDATION COMPLETED!")