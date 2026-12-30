# Day 2 - Data Cleaning Summary

## Cleaning operations

- launch_date: 0 invalid dates removed
- amfi_code: 0 non-numeric values converted to missing
- expense_ratio_pct: 0 non-numeric values converted to missing
- exit_load_pct: 0 non-numeric values converted to missing
- min_sip_amount: 0 non-numeric values converted to missing
- min_lumpsum_amount: 0 non-numeric values converted to missing
- fund_master: 0 duplicate rows removed
- date: 0 invalid dates removed
- amfi_code: 0 non-numeric values converted to missing
- nav: 0 non-numeric values converted to missing
- NAV values forward-filled: 0
- Invalid NAV values removed: 0
- nav_history: 0 duplicate rows removed
- date: 0 invalid dates removed
- aum_lakh_crore: 0 non-numeric values converted to missing
- aum_crore: 0 non-numeric values converted to missing
- num_schemes: 0 non-numeric values converted to missing
- aum_by_fund_house: 0 duplicate rows removed
- month: 0 invalid dates removed
- sip_inflow_crore: 0 non-numeric values converted to missing
- active_sip_accounts_crore: 0 non-numeric values converted to missing
- new_sip_accounts_lakh: 0 non-numeric values converted to missing
- sip_aum_lakh_crore: 0 non-numeric values converted to missing
- yoy_growth_pct: 0 non-numeric values converted to missing
- monthly_sip_inflows: 0 duplicate rows removed
- month: 0 invalid dates removed
- net_inflow_crore: 0 non-numeric values converted to missing
- category_inflows: 0 duplicate rows removed
- month: 0 invalid dates removed
- total_folios_crore: 0 non-numeric values converted to missing
- equity_folios_crore: 0 non-numeric values converted to missing
- debt_folios_crore: 0 non-numeric values converted to missing
- hybrid_folios_crore: 0 non-numeric values converted to missing
- others_folios_crore: 0 non-numeric values converted to missing
- industry_folio_count: 0 duplicate rows removed
- amfi_code: 0 non-numeric values converted to missing
- return_1yr_pct: 0 non-numeric values converted to missing
- return_3yr_pct: 0 non-numeric values converted to missing
- return_5yr_pct: 0 non-numeric values converted to missing
- benchmark_3yr_pct: 0 non-numeric values converted to missing
- alpha: 0 non-numeric values converted to missing
- beta: 0 non-numeric values converted to missing
- sharpe_ratio: 0 non-numeric values converted to missing
- sortino_ratio: 0 non-numeric values converted to missing
- std_dev_ann_pct: 0 non-numeric values converted to missing
- max_drawdown_pct: 0 non-numeric values converted to missing
- aum_crore: 0 non-numeric values converted to missing
- expense_ratio_pct: 0 non-numeric values converted to missing
- morningstar_rating: 0 non-numeric values converted to missing
- Unusual Sharpe ratios (absolute value > 5): 3
- Unusual Sortino ratios (absolute value > 5): 3
- Expense ratios outside 0.1%-2.5%: 0
- scheme_performance: 0 duplicate rows removed
- transaction_date: 0 invalid dates removed
- amfi_code: 0 non-numeric values converted to missing
- amount_inr: 0 non-numeric values converted to missing
- annual_income_lakh: 0 non-numeric values converted to missing
- Invalid KYC statuses: 0
- Invalid transaction types: 0
- Invalid transaction amounts removed: 0
- investor_transactions: 0 duplicate rows removed
- portfolio_date: 0 invalid dates removed
- amfi_code: 0 non-numeric values converted to missing
- weight_pct: 0 non-numeric values converted to missing
- market_value_cr: 0 non-numeric values converted to missing
- current_price_inr: 0 non-numeric values converted to missing
- portfolio_holdings: 0 duplicate rows removed
- date: 0 invalid dates removed
- close_value: 0 non-numeric values converted to missing
- benchmark_indices: 0 duplicate rows removed

## Output datasets

All 10 cleaned CSV files are stored in `data/processed/`.

Original source files in `data/raw/` were preserved.
