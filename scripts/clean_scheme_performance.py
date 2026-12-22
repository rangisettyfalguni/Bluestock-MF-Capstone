import pandas as pd
import os

# Step 1: Load original dataset
input_file = "data/raw/07_scheme_performance.csv"
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# Step 2: Identify numeric columns
numeric_columns = [
    "amfi_code",
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating"
]

# Step 3: Convert numeric columns
for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

# Step 4: Check missing values
print("\nMissing values after numeric conversion:")
print(df.isnull().sum())

# Step 5: Validate expense ratio
invalid_expense = df[
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
]

print("\nInvalid expense ratio records:")
print(len(invalid_expense))

# Step 6: Flag unusual Sharpe and Sortino ratios
anomalies = df[
    (df["sharpe_ratio"] > 5) |
    (df["sortino_ratio"] > 5)
]

print("\nUnusual Sharpe/Sortino records for review:")
print(anomalies[
    ["scheme_name", "sharpe_ratio", "sortino_ratio"]
].to_string(index=False))

# Step 7: Validate return columns
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct"
]

for column in return_columns:
    print(
        f"{column}:",
        df[column].notna().sum(),
        "numeric values"
    )

# Step 8: Check duplicate records
df = df.drop_duplicates()

# Step 9: Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/scheme_performance.csv"

df.to_csv(output_file, index=False)

# Step 10: Display final results
print("\nSCHEME PERFORMANCE CLEANING COMPLETED!")

print("Final shape:", df.shape)

print("\nExpense ratio summary:")
print(df["expense_ratio_pct"].describe())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("\nCleaned file saved at:", output_file)