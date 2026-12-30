# Vendor Risk Tiering Model

Ranks 200 vendors by inherent and residual risk so that reviews go to the riskiest first.
**All data is synthetic and randomly generated. It reflects no real company or vendor.**

## Method
- **Inherent risk (20-100):** data sensitivity 30%, business criticality 30%, system access 25%, regulatory exposure 15%
- **Residual risk:** inherent x (1 - 0.6 x control score / 100), plus 5 points per incident in the past 12 months, capped at 100
- **Tiers:** Critical 55+, High 42+, Moderate 28+, Low below 28

## Findings
- 80 of 200 vendors (40%) are High (57) or Critical (23) after controls
- 46 vendors combine high inherent risk (55+) with weak controls (below 50): review these first
- Payments has the highest average residual risk (42.1), but category averages are close (38.2-42.1)

## Run it
    python score.py

Requires Python 3 only. Output is saved to `data/vendor_scores.csv`; queries are in `sql/analysis.sql`.

## Limitations
Weights and thresholds are illustrative judgment calls, and random data shows the method, not real trends.
