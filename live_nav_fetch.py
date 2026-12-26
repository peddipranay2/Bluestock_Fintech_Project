import requests
import pandas as pd
from pathlib import Path

# Mutual fund scheme codes
scheme_codes = {
    "HDFC Top 100 Direct": 125497,
    "SBI Bluechip": 119551,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841
}

output_folder = Path("data/raw")
output_folder.mkdir(parents=True, exist_ok=True)

for fund_name, scheme_code in scheme_codes.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    print(f"\nFetching {fund_name}...")

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        nav_data = pd.DataFrame(data["data"])

        nav_data["amfi_code"] = scheme_code

        filename = f"{scheme_code}_nav.csv"

        nav_data.to_csv(output_folder / filename, index=False)

        print(f"Saved successfully: {filename}")

    except Exception as error:
        print(f"Error fetching {fund_name}: {error}")

print("\nNAV fetching completed!")