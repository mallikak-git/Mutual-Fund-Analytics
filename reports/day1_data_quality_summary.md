# Day 1 data quality summary

## fund_master
- Rows: 40; columns: 15
- Missing cells: 0; duplicate rows: 0; fully blank rows: 0
- Columns: amfi_code, fund_house, scheme_name, category, sub_category, plan, launch_date, benchmark, expense_ratio_pct, exit_load_pct, min_sip_amount, min_lumpsum_amount, fund_manager, risk_category, sebi_category_code

## nav_history
- Rows: 46,000; columns: 3
- Missing cells: 0; duplicate rows: 0; fully blank rows: 0
- Columns: amfi_code, date, nav

## aum_by_fund_house
- Rows: 90; columns: 5
- Missing cells: 0; duplicate rows: 0; fully blank rows: 0
- Columns: date, fund_house, aum_lakh_crore, aum_crore, num_schemes

## monthly_sip_inflows
- Rows: 48; columns: 6
- Missing cells: 12; duplicate rows: 0; fully blank rows: 0
- Columns: month, sip_inflow_crore, active_sip_accounts_crore, new_sip_accounts_lakh, sip_aum_lakh_crore, yoy_growth_pct

## category_inflows
- Rows: 144; columns: 3
- Missing cells: 0; duplicate rows: 0; fully blank rows: 0
- Columns: month, category, net_inflow_crore

## industry_folio_count
- Rows: 21; columns: 6
- Missing cells: 0; duplicate rows: 0; fully blank rows: 0
- Columns: month, total_folios_crore, equity_folios_crore, debt_folios_crore, hybrid_folios_crore, others_folios_crore

## scheme_performance
- Rows: 40; columns: 19
- Missing cells: 0; duplicate rows: 0; fully blank rows: 0
- Columns: amfi_code, scheme_name, fund_house, category, plan, return_1yr_pct, return_3yr_pct, return_5yr_pct, benchmark_3yr_pct, alpha, beta, sharpe_ratio, sortino_ratio, std_dev_ann_pct, max_drawdown_pct, aum_crore, expense_ratio_pct, morningstar_rating, risk_grade

## investor_transactions
- Rows: 32,778; columns: 13
- Missing cells: 0; duplicate rows: 0; fully blank rows: 0
- Columns: investor_id, transaction_date, amfi_code, transaction_type, amount_inr, state, city, city_tier, age_group, gender, annual_income_lakh, payment_mode, kyc_status

## portfolio_holdings
- Rows: 322; columns: 8
- Missing cells: 0; duplicate rows: 0; fully blank rows: 0
- Columns: amfi_code, stock_symbol, stock_name, sector, weight_pct, market_value_cr, current_price_inr, portfolio_date

## benchmark_indices
- Rows: 8,050; columns: 3
- Missing cells: 0; duplicate rows: 0; fully blank rows: 0
- Columns: date, index_name, close_value

- Unique fund houses (10): Aditya Birla Sun Life MF, Axis Mutual Fund, DSP Mutual Fund, HDFC Mutual Fund, ICICI Prudential MF, Kotak Mahindra MF, Mirae Asset MF, Nippon India MF, SBI Mutual Fund, UTI Mutual Fund
- Unique categories (2): Debt, Equity
- Unique sub-categories (12): ELSS, Flexi Cap, Gilt, Index, Index/ETF, Large & Mid Cap, Large Cap, Liquid, Mid Cap, Short Duration, Small Cap, Value
- Unique risk grades (5): High, Low, Moderate, Moderately High, Very High

## AMFI scheme-code validation
- Distinct codes in fund_master: 40
- Distinct codes in nav_history: 40
- Master codes absent from NAV history: 0
- NAV codes absent from fund master: 0
- Missing master codes (first 100): []
- Note: AMFI scheme codes are identifiers, not a documented field-by-field encoding of AMC/category/plan. Treat them as keys; derive attributes from master data.
