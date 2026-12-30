# FM Operations & Quality Analytics

A practical Facility Management analytics portfolio project built with **Python, pandas and Matplotlib**. It uses a fully synthetic service-request dataset and demonstrates operational KPI design, SLA monitoring, quality analysis and management reporting.

> **Data notice:** All records in this repository are synthetic and created for demonstration. They are not TMG, Madinaty, customer, employee or operational records.

## Business problem
Facility Management teams handle complaints, maintenance requests and quality observations across zones and service categories. Managers need a consistent way to understand workload, response and resolution performance, SLA compliance, recurring issues and the operational drivers behind delays.

## What this project delivers
- Clean, reproducible analysis from a CSV source.
- Complaint and observation volume tracking.
- SLA compliance for eligible closed requests.
- Average and median response/resolution time.
- Open backlog and ageing indicators.
- Performance by zone, service category and operating team.
- Recurring-request and root-cause analysis.
- Exportable KPI summary tables and PNG charts.

## KPI definitions
| KPI | Definition |
|---|---|
| Total Requests | Count of unique request IDs |
| Closed Requests | Requests with status `Completed` |
| Open Backlog | Requests not in `Completed` or `Cancelled` status |
| SLA Compliance % | Completed requests resolved within their SLA ÷ completed requests with valid SLA |
| Avg. Resolution Hours | Mean resolution hours for completed requests |
| Median Resolution Hours | Median resolution hours for completed requests |
| Repeat Rate % | Requests flagged as repeat within 7 days ÷ total requests |
| Avg. First Response Hours | Mean first-response hours across requests with a recorded response |

SLA compliance is calculated only for completed requests with a valid SLA and resolution duration. Cancelled requests are excluded from the SLA denominator. The dataset intentionally includes open, in-process and cancelled records so backlog logic can be demonstrated.

## Repository structure
```
FM-Operations-Quality-Analytics/
├── data/
│   └── service_requests.csv
├── docs/
│   └── data_dictionary.md
├── outputs/                 # generated locally; ignored by Git
├── src/
│   └── analyze_fm.py
├── .gitignore
└── requirements.txt
```

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python src/analyze_fm.py
   ```
5. Review the generated files in `outputs/`.

## Example outputs
The script creates:
- `outputs/kpi_summary.csv`
- `outputs/sla_by_team.csv`
- `outputs/requests_by_category.csv`
- `outputs/monthly_request_volume.png`
- `outputs/sla_by_team.png`
- `outputs/requests_by_category.png`

## Analytical approach
1. Validate required columns and parse dates.
2. Standardize statuses and calculate durations where needed.
3. Apply explicit inclusion/exclusion rules to each KPI.
4. Aggregate performance by time, zone, category and team.
5. Export concise management-ready tables and charts.

## Limitations and next steps
This is a portfolio demonstration, not a production CMMS integration. The synthetic records do not represent real operational performance. Further enhancements could include Power BI modelling, interactive filters, statistical control charts, Pareto analysis, repeat-request matching from address/category/time windows, and automated data-quality tests.

## Author
Portfolio project by Youssef Mohamed — Facility Management Operations & Quality Analytics.
