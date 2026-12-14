# E-commerce checkout A/B test

Portfolio simulation using synthetic user-level data (30,000 users, fixed random seed). No real company or customer data. Treatment conversion probability is intentionally set to 11.2% versus 10% for control.

## Business question
Should a redesigned checkout be considered for rollout? Primary metric: proportion of assigned users converting. Randomization unit: user. Two-sided alpha 0.05, target power 80%, assumed minimum detectable absolute effect 1.2 percentage points. Analyze once at a fixed sample size; no repeated peeking.

## Run
`pip install -r requirements.txt` then `python generate_data.py` and `python analysis.py`. SQL examples are in analysis.sql (import CSV into SQLite first).

## Results from the fixed seed
```text
           users  conversions      rate
variant                                
control    15019         1491  0.099274
treatment  14981         1689  0.112743
 absolute_uplift  relative_uplift  p_value   ci_low  ci_high  srm_p_value  planned_users_per_group
        0.013469          0.13567 0.000151 0.006503 0.020438     0.826344             10322.665142
```

Interpret the p-value against 0.05 and the confidence interval against zero. SRM chi-square tests the expected 50/50 assignment; a non-significant result does not prove randomization validity. Compare achieved sample size with planned size. Device breakdowns are exploratory, not confirmatory. Statistical significance does not establish business value. Revenue and guardrail outcomes are unavailable, so no real rollout recommendation can be validated. For a real test, monitor revenue per user, checkout errors and refunds before rollout.

## Tableau (manual exercise, workbook not included)
Connect to outputs/variant_summary.csv, experiment_metrics.csv and device_summary.csv as separate sources. Build conversion bars by variant, KPI cards for uplift and p-value, and device comparison. Format rates as percentages. Label confidence interval as absolute difference. Publish a screenshot or Tableau Public link after creating and checking the dashboard.

## Limitations
Synthetic independent observations, no time dimension, no real assignment logs, revenue or guardrails. The simulation demonstrates methodology rather than evidence of actual commercial impact.
