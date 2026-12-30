# KPI Glossary

This glossary documents the calculations used by the demo pipeline. The source dataset is synthetic; these definitions are examples and should be reviewed before being used in a live FM environment.

| Metric | Numerator / calculation | Denominator / population | Important caveat |
| --- | --- | --- | --- |
| Total requests | Count of unique `request_id` | All source rows after validation | Cancelled requests remain in volume. |
| Completed requests | Count where status = `Completed` | Not applicable | Status matching is exact after whitespace trimming. |
| Active backlog | Count where status is neither `Completed` nor `Cancelled` | Not applicable | Includes all other statuses in the source. |
| SLA eligible closures | Completed requests with non-null resolution duration and positive SLA target | Not applicable | Missing durations are excluded, not treated as zero. |
| SLA compliance | Eligible completed requests with resolution hours <= SLA hours | All SLA-eligible completed requests | Report the eligible count with the percentage. |
| Average resolution | Mean of recorded resolution hours | Completed requests with a recorded duration | Sensitive to long-running outliers. |
| Median resolution | Median of recorded resolution hours | Completed requests with a recorded duration | Useful alongside the mean for skewed duration data. |
| Repeat request rate | Mean of the repeat-within-7-days flag | Rows with a non-missing repeat flag | The flag is supplied synthetic data, not inferred from real addresses. |

## Recommended reporting practice

1. Display the SLA-eligible closure count next to the compliance percentage.
2. Show missing-data coverage for response and resolution durations.
3. Keep cancelled volume visible while excluding it from SLA compliance.
4. Compare average and median durations; do not rely on the average alone.
5. State the reporting period, refresh date, and status mapping in every operational report.
6. Confirm working-hours, pause-clock, priority, and SLA-calendar rules with the business owner before adopting these calculations.
