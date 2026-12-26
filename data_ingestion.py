import pandas as pd
from pathlib import Path

# Find CSV files inside data/raw
data_folder = Path("data/raw")

csv_files = list(data_folder.glob("*.csv"))

if not csv_files:
    print("No CSV files found in data/raw folder.")

for file in csv_files:
    print("\nFile Name:", file.name)

    try:
        df = pd.read_csv(file)

        print("Shape:", df.shape)
        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

    except Exception as e:
        print("Error:", e)
        # Explore Fund Master Dataset

from pathlib import Path
import pandas as pd

data_folder = Path("data/raw")

for file in data_folder.glob("*.csv"):
    if "fund" in file.name.lower() and "master" in file.name.lower():

        fund_df = pd.read_csv(file)

        print("\n========== FUND MASTER ANALYSIS ==========")

        print("\nColumn Names:")
        print(fund_df.columns.tolist())

        print("\nUnique Fund Houses:")
        print(fund_df.iloc[:, 0].nunique())

        print("\nDataset Shape:")
        print(fund_df.shape)

        print("\nFirst 5 Rows:")
        print(fund_df.head())

        print("\nUnique Fund Houses:")
print(fund_df["fund_house"].unique())

print("\nUnique Categories:")
print(fund_df["category"].unique())

print("\nUnique Sub-Categories:")
print(fund_df["sub_category"].unique())

print("\nUnique Risk Categories:")
print(fund_df["risk_category"].unique())
        # Validate AMFI Codes

fund_master_file = next(data_folder.glob("*fund_master*.csv"))
nav_history_file = next(data_folder.glob("*nav_history*.csv"))

fund_df = pd.read_csv(fund_master_file)
nav_df = pd.read_csv(nav_history_file)

fund_codes = set(fund_df["amfi_code"].dropna().astype(int))
nav_codes = set(nav_df["amfi_code"].dropna().astype(int))

missing_codes = fund_codes - nav_codes

print("\n========== AMFI CODE VALIDATION ==========")
print("Total AMFI codes in Fund Master:", len(fund_codes))
print("Total AMFI codes in NAV History:", len(nav_codes))
print("Missing AMFI codes:", len(missing_codes))
print("Missing code list:", sorted(missing_codes))
