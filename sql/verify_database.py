import pandas as pd
import sqlite3

# Connect to database
connection = sqlite3.connect("bluestock_mf.db")

folder = "data/processed/"

# Compare CSV row counts with database row counts
tables = {
    "dim_fund": "fund_master_cleaned.csv",
    "fact_nav": "nav_history_cleaned.csv",
    "fact_transactions": "investor_transactions_cleaned.csv",
    "fact_performance": "scheme_performance_cleaned.csv",
    "fact_aum": "aum_by_fund_house_cleaned.csv",
    "portfolio_holdings": "portfolio_holdings_cleaned.csv",
    "benchmark_indices": "benchmark_indices_cleaned.csv",
    "monthly_sip_inflows": "monthly_sip_inflows_cleaned.csv",
    "category_inflows": "category_inflows_cleaned.csv",
    "industry_folio_count": "industry_folio_count_cleaned.csv"
}

print("\nDATABASE VERIFICATION REPORT\n")

for table, filename in tables.items():

    csv_count = len(pd.read_csv(folder + filename))

    database_count = pd.read_sql(
        f"SELECT COUNT(*) AS total FROM {table}",
        connection
    ).iloc[0]["total"]

    status = "PASSED" if csv_count == database_count else "MISMATCH"

    print(f"{table}:")
    print(f"CSV Rows: {csv_count}")
    print(f"Database Rows: {database_count}")
    print(f"Status: {status}")
    print("--------------------------")

connection.close()