# Vendor Monitoring and KRI Dashboard

Tracks four key risk indicators (KRIs) across 200 vendors for 12 months and flags months that cross an escalation threshold.
**All data is synthetic. Thresholds are illustrative.**

Vendor tiers come from the companion vendor risk tiering model.

## Results
| KRI (% of vendors) | Jan | Dec | Threshold | Months escalated |
|---|---|---|---|---|
| Overdue assessments | 7.0% | 5.0% | 5% | 5 |
| Expired SOC 2 reports | 2.5% | 5.0% | 4% | 10 |
| SLA breaches | 5.5% | 6.0% | 5% | 5 |
| Vendors with open findings | 2.0% | 10.0% | 8% | 5 |

## Run it
    python monitor.py

Requires Python 3 only. Outputs `data/kri_summary.csv` (trends) and `data/vendor_monthly.csv` (vendor detail).
