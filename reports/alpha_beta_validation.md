
# Alpha and Beta Validation Report

## Project
Bluestock Mutual Fund Analytics

## Validation Findings

1. All 40 mutual fund schemes were matched with NIFTY100
   using trading dates.

2. Each fund had 1,149 matched daily return observations.

3. Average correlation of the 40 funds with NIFTY100:
   -0.0023

4. Correlation between NIFTY50 and NIFTY100:
   -0.0509

5. The NIFTY50 index fund in the supplied dataset also
   showed an unexpectedly low correlation with NIFTY100.

## Conclusion

The supplied benchmark and NAV return series exhibit
unexpectedly weak relationships.

Although Alpha and Beta were calculated using OLS
regression, these results should not be interpreted as
reliable real-world market sensitivity estimates.

The calculated values have been retained for analytical
demonstration, with this data-quality limitation disclosed.

## Recommendation

Validate the source data before using Alpha, Beta,
or benchmark-relative rankings for investment decisions.
