import pandas as pd
from sqlalchemy import create_engine

# Connect to SQLite database
engine = create_engine("sqlite:///bluestock_mf.db")

# Load cleaned CSV files
folder = "data/processed/"

fund = pd.read_csv(folder + "fund_master_cleaned.csv")
nav = pd.read_csv(folder + "nav_history_cleaned.csv")
transactions = pd.read_csv(folder + "investor_transactions_cleaned.csv")
performance = pd.read_csv(folder + "scheme_performance_cleaned.csv")
aum = pd.read_csv(folder + "aum_by_fund_house_cleaned.csv")

portfolio = pd.read_csv(folder + "portfolio_holdings_cleaned.csv")
benchmark = pd.read_csv(folder + "benchmark_indices_cleaned.csv")
sip = pd.read_csv(folder + "monthly_sip_inflows_cleaned.csv")
category = pd.read_csv(folder + "category_inflows_cleaned.csv")
folios = pd.read_csv(folder + "industry_folio_count_cleaned.csv")

# Convert date columns
nav["date"] = pd.to_datetime(nav["date"])
transactions["transaction_date"] = pd.to_datetime(transactions["transaction_date"])
aum["date"] = pd.to_datetime(aum["date"])
portfolio["portfolio_date"] = pd.to_datetime(portfolio["portfolio_date"])
benchmark["date"] = pd.to_datetime(benchmark["date"])

# Convert monthly dates to the first day of each month
for df in [sip, category, folios]:
    df["month"] = pd.to_datetime(df["month"])

# Create a common date list
all_dates = pd.concat([
    nav["date"],
    transactions["transaction_date"],
    aum["date"],
    portfolio["portfolio_date"],
    benchmark["date"],
    sip["month"],
    category["month"],
    folios["month"]
]).dropna().drop_duplicates()

all_dates = pd.to_datetime(all_dates).sort_values()

# Create Date ID in YYYYMMDD format
dim_date = pd.DataFrame({"full_date": all_dates})
dim_date["date_id"] = dim_date["full_date"].dt.strftime("%Y%m%d").astype(int)
dim_date["day"] = dim_date["full_date"].dt.day
dim_date["month"] = dim_date["full_date"].dt.month
dim_date["year"] = dim_date["full_date"].dt.year
dim_date["quarter"] = dim_date["full_date"].dt.quarter
dim_date["month_name"] = dim_date["full_date"].dt.month_name()
dim_date["day_name"] = dim_date["full_date"].dt.day_name()

date_map = dict(zip(dim_date["full_date"], dim_date["date_id"]))

# Load schema
with engine.begin() as connection:
    with open("sql/schema.sql", "r") as file:
        schema = file.read()

    for statement in schema.split(";"):
        if statement.strip():
            connection.exec_driver_sql(statement)

# Load Fund Dimension
fund.to_sql("dim_fund", engine, if_exists="append", index=False)

# Load Date Dimension
dim_date.to_sql("dim_date", engine, if_exists="append", index=False)

# Prepare NAV fact table
nav["date_id"] = nav["date"].map(date_map)
fact_nav = nav[["amfi_code", "date_id", "nav"]]
fact_nav.to_sql("fact_nav", engine, if_exists="append", index=False)

# Prepare Transactions fact table
transactions["date_id"] = transactions["transaction_date"].map(date_map)
fact_transactions = transactions.drop(columns=["transaction_date"])
fact_transactions.to_sql("fact_transactions", engine, if_exists="append", index=False)

# Prepare Performance fact table
fact_performance = performance.drop(
    columns=["scheme_name", "fund_house", "category", "plan"]
)
fact_performance.to_sql("fact_performance", engine, if_exists="append", index=False)

# Prepare AUM fact table
aum["date_id"] = aum["date"].map(date_map)
fact_aum = aum.drop(columns=["date"])
fact_aum.to_sql("fact_aum", engine, if_exists="append", index=False)

# Load the remaining cleaned datasets
portfolio.to_sql("portfolio_holdings", engine, if_exists="replace", index=False)
benchmark.to_sql("benchmark_indices", engine, if_exists="replace", index=False)
sip.to_sql("monthly_sip_inflows", engine, if_exists="replace", index=False)
category.to_sql("category_inflows", engine, if_exists="replace", index=False)
folios.to_sql("industry_folio_count", engine, if_exists="replace", index=False)

print("Database loading completed successfully!")