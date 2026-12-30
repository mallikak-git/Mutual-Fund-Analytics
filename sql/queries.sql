
-- ============================================
-- MUTUAL FUND ANALYTICS
-- DAY 2 - 10 ANALYTICAL SQL QUERIES
-- ============================================

-- QUERY 1: Top 5 funds by AUM
SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f ON p.fund_id = f.fund_id
ORDER BY p.aum_crore DESC
LIMIT 5;


-- QUERY 2: Average NAV per month
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d ON n.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- QUERY 3: SIP year-over-year growth
SELECT
    strftime('%Y', month) AS year,
    ROUND(AVG(yoy_growth_pct), 2) AS average_yoy_growth_pct
FROM monthly_sip_inflows
WHERE yoy_growth_pct IS NOT NULL
GROUP BY strftime('%Y', month)
ORDER BY year;


-- QUERY 4: Number and value of transactions by state
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- QUERY 5: Funds with expense ratio below 1%
SELECT
    scheme_name,
    fund_house,
    category,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;


-- QUERY 6: Top 10 schemes by three-year returns
SELECT
    f.scheme_name,
    f.fund_house,
    f.category,
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.fund_id = f.fund_id
WHERE p.return_3yr_pct IS NOT NULL
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- QUERY 7: Transaction summary by transaction type
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr,
    ROUND(AVG(amount_inr), 2) AS average_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;


-- QUERY 8: Average three-year returns by fund category
SELECT
    f.category,
    COUNT(*) AS number_of_funds,
    ROUND(AVG(p.return_3yr_pct), 2) AS average_3yr_return_pct
FROM fact_performance p
JOIN dim_fund f ON p.fund_id = f.fund_id
WHERE p.return_3yr_pct IS NOT NULL
GROUP BY f.category
ORDER BY average_3yr_return_pct DESC;


-- QUERY 9: Portfolio exposure by sector
SELECT
    sector,
    COUNT(*) AS number_of_holdings,
    ROUND(SUM(weight_pct), 2) AS total_weight_pct,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM portfolio_holdings
GROUP BY sector
ORDER BY total_weight_pct DESC;


-- QUERY 10: AUM by fund house
SELECT
    fund_house,
    ROUND(AVG(aum_crore), 2) AS average_aum_crore,
    ROUND(MAX(aum_crore), 2) AS highest_aum_crore,
    MAX(num_schemes) AS maximum_scheme_count
FROM fact_aum
GROUP BY fund_house
ORDER BY average_aum_crore DESC;
