-- ============================================
-- BLUESTOCK MUTUAL FUND ANALYTICS
-- 10 ANALYTICAL SQL QUERIES
-- ============================================


-- QUERY 1: Top 5 Fund Houses by Latest AUM

SELECT
    a.fund_house,
    ROUND(a.aum_crore, 2) AS latest_aum_crore
FROM fact_aum a
JOIN (
    SELECT
        fund_house,
        MAX(date) AS latest_date
    FROM fact_aum
    GROUP BY fund_house
) latest
ON a.fund_house = latest.fund_house
AND a.date = latest.latest_date
ORDER BY a.aum_crore DESC
LIMIT 5;


-- QUERY 2: Average NAV Per Month

SELECT
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY strftime('%Y-%m', date)
ORDER BY month;


-- QUERY 3: Monthly SIP Inflow and Year-on-Year Growth

SELECT
    month,
    ROUND(sip_inflow_crore, 2) AS sip_inflow_crore,
    ROUND(yoy_growth_pct, 2) AS yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;


-- QUERY 4: Investor Transactions by State

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_transaction_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- QUERY 5: Mutual Funds with Expense Ratio Below 1%

SELECT
    scheme_name,
    fund_house,
    ROUND(expense_ratio_pct, 2) AS expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct ASC;


-- QUERY 6: Number of Transactions by Transaction Type

SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY transaction_count DESC;


-- QUERY 7: Top 10 Funds by 5-Year Returns

SELECT
    scheme_name,
    fund_house,
    ROUND(return_5yr_pct, 2) AS return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;


-- QUERY 8: Average Fund Performance by Category

SELECT
    category,
    ROUND(AVG(return_1yr_pct), 2) AS avg_1yr_return,
    ROUND(AVG(return_3yr_pct), 2) AS avg_3yr_return,
    ROUND(AVG(return_5yr_pct), 2) AS avg_5yr_return
FROM fact_performance
GROUP BY category
ORDER BY avg_5yr_return DESC;


-- QUERY 9: Portfolio Holdings by Sector

SELECT
    sector,
    COUNT(*) AS total_holdings,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM portfolio_holdings
GROUP BY sector
ORDER BY total_market_value_cr DESC;


-- QUERY 10: Latest Benchmark Index Values

SELECT
    index_name,
    date,
    ROUND(close_value, 2) AS latest_close_value
FROM benchmark_indices b
WHERE date = (
    SELECT MAX(date)
    FROM benchmark_indices b2
    WHERE b2.index_name = b.index_name
)
ORDER BY index_name;
