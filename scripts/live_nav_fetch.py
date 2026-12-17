import requests
import pandas as pd
import os

# Create output folder
os.makedirs("data/raw", exist_ok=True)

# Mutual fund scheme codes
schemes = {
    "HDFC_Top_100": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

all_data = []

for scheme_name, code in schemes.items():

    print("\nFetching:", scheme_name)

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        df = pd.DataFrame(result["data"])

        df["scheme_code"] = code
        df["scheme_name"] = scheme_name

        filename = f"data/raw/{scheme_name}_NAV.csv"

        df.to_csv(filename, index=False)

        all_data.append(df)

        print("SUCCESS:", scheme_name)
        print("Records:", len(df))
        print("Saved:", filename)

    except Exception as e:
        print("FAILED:", scheme_name)
        print("Error:", e)

# Save combined NAV data
if all_data:
    combined = pd.concat(all_data, ignore_index=True)

    combined.to_csv(
        "data/raw/live_nav_all_schemes.csv",
        index=False
    )

    print("\nCombined NAV file saved!")

print("\nLIVE NAV FETCH COMPLETED!")