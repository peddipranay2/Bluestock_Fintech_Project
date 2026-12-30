import pandas as pd

# Load NAV data
df = pd.read_csv("data/raw/nav_history.csv")

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Sort by AMFI code and date
df = df.sort_values(["amfi_code", "date"])

# Remove duplicate records
df = df.drop_duplicates()

# Keep only positive NAV values
df = df[df["nav"] > 0]

# Save cleaned dataset
df.to_csv("data/processed/nav_history_cleaned.csv", index=False)

print("NAV cleaning completed successfully!")
print("Final dataset shape:", df.shape)
# Clean Investor Transactions

import glob

# Find and load investor transactions file
file_path = glob.glob("data/raw/*investor_transactions*.csv")[0]
transactions = pd.read_csv(file_path)

# Convert transaction date to datetime
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
)

# Standardize transaction types
transactions["transaction_type"] = (
    transactions["transaction_type"].str.strip().str.title()
)

# Remove duplicate records
transactions = transactions.drop_duplicates()

# Keep only positive transaction amounts
transactions = transactions[transactions["amount_inr"] > 0]

# Save cleaned file
transactions.to_csv(
    "data/processed/investor_transactions_cleaned.csv",
    index=False
)

print("\nInvestor transactions cleaning completed!")
print("Final shape:", transactions.shape)
# Clean Scheme Performance

file_path = glob.glob("data/raw/*scheme_performance*.csv")[0]
performance = pd.read_csv(file_path)

# Convert numeric columns
numeric_columns = [
    "return_1yr_pct", "return_3yr_pct", "return_5yr_pct",
    "benchmark_3yr_pct", "alpha", "beta", "sharpe_ratio",
    "sortino_ratio", "std_dev_ann_pct", "max_drawdown_pct",
    "aum_crore", "expense_ratio_pct"
]

for col in numeric_columns:
    performance[col] = pd.to_numeric(
        performance[col], errors="coerce"
    )

# Remove duplicate records
performance = performance.drop_duplicates()

# Keep valid expense ratios
performance = performance[
    (performance["expense_ratio_pct"] >= 0.1) &
    (performance["expense_ratio_pct"] <= 2.5)
]

# Save cleaned dataset
performance.to_csv(
    "data/processed/scheme_performance_cleaned.csv",
    index=False
)

print("\nScheme Performance cleaning completed!")
print("Final shape:", performance.shape)
# Clean Portfolio Holdings

file_path = glob.glob("data/raw/*portfolio_holdings*.csv")[0]
holdings = pd.read_csv(file_path)

# Convert portfolio date to datetime
holdings["portfolio_date"] = pd.to_datetime(
    holdings["portfolio_date"]
)

# Remove duplicate records
holdings = holdings.drop_duplicates()

# Keep valid numeric values
holdings = holdings[
    (holdings["weight_pct"] >= 0) &
    (holdings["market_value_cr"] >= 0) &
    (holdings["current_price_inr"] > 0)
]

# Save cleaned dataset
holdings.to_csv(
    "data/processed/portfolio_holdings_cleaned.csv",
    index=False
)

print("\nPortfolio Holdings cleaning completed!")
print("Final shape:", holdings.shape)
# Clean Benchmark Indices

file_path = glob.glob("data/raw/*benchmark_indices*.csv")[0]
benchmark = pd.read_csv(file_path)

# Convert date to datetime
benchmark["date"] = pd.to_datetime(benchmark["date"])

# Remove duplicate records
benchmark = benchmark.drop_duplicates()

# Keep only positive closing values
benchmark = benchmark[benchmark["close_value"] > 0]

# Sort by index name and date
benchmark = benchmark.sort_values(["index_name", "date"])

# Save cleaned dataset
benchmark.to_csv(
    "data/processed/benchmark_indices_cleaned.csv",
    index=False
)

print("\nBenchmark Indices cleaning completed!")
print("Final shape:", benchmark.shape)
# Clean Fund Master

file_path = glob.glob("data/raw/*fund_master*.csv")[0]
fund_master = pd.read_csv(file_path)

# Convert launch date to datetime
fund_master["launch_date"] = pd.to_datetime(
    fund_master["launch_date"]
)

# Remove duplicate records
fund_master = fund_master.drop_duplicates(
    subset=["amfi_code"]
)

# Save cleaned dataset
fund_master.to_csv(
    "data/processed/fund_master_cleaned.csv",
    index=False
)

print("\nFund Master cleaning completed!")
print("Final shape:", fund_master.shape)
# Clean AUM by Fund House

file_path = glob.glob("data/raw/*aum_by_fund_house*.csv")[0]
aum = pd.read_csv(file_path)

# Convert date to datetime
aum["date"] = pd.to_datetime(aum["date"])

# Remove duplicate records
aum = aum.drop_duplicates()

# Keep only valid AUM and scheme counts
aum = aum[
    (aum["aum_lakh_crore"] > 0) &
    (aum["aum_crore"] > 0) &
    (aum["num_schemes"] > 0)
]

# Save cleaned dataset
aum.to_csv(
    "data/processed/aum_by_fund_house_cleaned.csv",
    index=False
)

print("\nAUM cleaning completed!")
print("Final shape:", aum.shape)
# Clean Monthly SIP Inflows

file_path = glob.glob("data/raw/*monthly_sip_inflows*.csv")[0]
sip = pd.read_csv(file_path)

# Convert month to datetime
sip["month"] = pd.to_datetime(sip["month"], format="%Y-%m")

# Remove duplicate records
sip = sip.drop_duplicates()

# Keep valid positive values
sip = sip[
    (sip["sip_inflow_crore"] > 0) &
    (sip["active_sip_accounts_crore"] > 0) &
    (sip["new_sip_accounts_lakh"] > 0) &
    (sip["sip_aum_lakh_crore"] > 0)
]

# Keep missing YoY values unchanged
# They are expected for the first 12 months.

# Save cleaned dataset
sip.to_csv(
    "data/processed/monthly_sip_inflows_cleaned.csv",
    index=False
)

print("\nMonthly SIP Inflows cleaning completed!")
print("Final shape:", sip.shape)
# Clean Category Inflows

file_path = glob.glob("data/raw/*category_inflows*.csv")[0]
category = pd.read_csv(file_path)

# Convert month to datetime
category["month"] = pd.to_datetime(
    category["month"], format="%Y-%m"
)

# Remove duplicate records
category = category.drop_duplicates()

# Keep valid inflow values
category = category[
    category["net_inflow_crore"].notna()
]

# Save cleaned dataset
category.to_csv(
    "data/processed/category_inflows_cleaned.csv",
    index=False
)

print("\nCategory Inflows cleaning completed!")
print("Final shape:", category.shape)
# Clean Industry Folio Count

file_path = glob.glob("data/raw/*industry_folio_count*.csv")[0]
folios = pd.read_csv(file_path)

# Convert month to datetime
folios["month"] = pd.to_datetime(
    folios["month"], format="%Y-%m"
)

# Remove duplicate records
folios = folios.drop_duplicates()

# Keep valid folio values
folio_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

folios = folios[(folios[folio_columns] >= 0).all(axis=1)]

# Save cleaned dataset
folios.to_csv(
    "data/processed/industry_folio_count_cleaned.csv",
    index=False
)

print("\nIndustry Folio Count cleaning completed!")
print("Final shape:", folios.shape)