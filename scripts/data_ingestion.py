import pandas as pd
import os

DATA_FOLDER = "data/raw"

csv_files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".csv")]

print("TOTAL CSV FILES FOUND:", len(csv_files))

for file in csv_files:
    file_path = os.path.join(DATA_FOLDER, file)

    print("\n" + "=" * 60)
    print("DATASET:", file)
    print("=" * 60)

    try:
        df = pd.read_csv(file_path)

        print("\nSHAPE:")
        print(df.shape)

        print("\nDATA TYPES:")
        print(df.dtypes)

        print("\nFIRST FIVE ROWS:")
        print(df.head())

        print("\nMISSING VALUES:")
        print(df.isnull().sum())

        print("\nDUPLICATE ROWS:")
        print(df.duplicated().sum())

    except Exception as e:
        print("ERROR:", e)

print("\nDATA INGESTION COMPLETED!")