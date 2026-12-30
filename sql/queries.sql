-- Query 1: Top 5 Mutual Funds by AUM

SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;

-- Query 2: Average NAV per Month

SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 4) AS average_nav
FROM fact_nav n
JOIN dim_date d
    ON n.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;

-- Query 3: SIP Year-over-Year Growth

SELECT
    year,
    ROUND(AVG(yoy_growth_pct), 2) AS average_yoy_growth_pct
FROM (
    SELECT
        CAST(strftime('%Y', month) AS INTEGER) AS year,
        yoy_growth_pct
    FROM monthly_sip_inflows
)
GROUP BY year
ORDER BY year;

-- Query 4: Investor Transactions by State

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_transaction_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- Query 5: Funds with Expense Ratio Below 1%

SELECT
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;

-- Query 6: Average 3-Year Returns by Fund Category

SELECT
    f.category,
    ROUND(AVG(p.return_3yr_pct), 2) AS average_3yr_return
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
GROUP BY f.category
ORDER BY average_3yr_return DESC;

-- Query 7: Top 5 Funds by Sharpe Ratio

SELECT
    f.scheme_name,
    f.fund_house,
    p.sharpe_ratio
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
ORDER BY p.sharpe_ratio DESC
LIMIT 5;

-- Query 8: Total SIP Inflows by Year

SELECT
    strftime('%Y', month) AS year,
    ROUND(SUM(sip_inflow_crore), 2) AS total_sip_inflow
FROM monthly_sip_inflows
GROUP BY year
ORDER BY year;

-- Query 9: Total Transactions by Transaction Type

SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_transactions DESC;

-- Query 10: Number of Funds by Category

SELECT
    category,
    COUNT(*) AS total_funds
FROM dim_fund
GROUP BY category
ORDER BY total_funds DESC;