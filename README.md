# FM Operations & Quality Analytics

**A portfolio project demonstrating data analytics for Facility Management operations.** Built with Python, pandas, Matplotlib and Streamlit.

> **Data integrity notice:** This repository uses generated synthetic records only. It contains no TMG, Madinaty, customer, employee or confidential operational data. The metrics are illustrative and must not be interpreted as real business performance.

## Business use case
Facility Management leaders need a consistent view of service demand, SLA delivery, backlog, service-team performance and recurring quality issues. This project turns a service-request export into reproducible KPIs, diagnostic tables and a filterable management dashboard.

## Features
- Data validation and automated quality checks.
- Complaint and quality-observation volume analysis.
- SLA compliance using eligible completed requests only.
- Average and median response/resolution duration.
- Active backlog and cancellation visibility.
- Performance breakdown by zone, category, operating team and priority.
- Monthly workload trends and root-cause Pareto analysis.
- CSV outputs and PNG management charts.
- Interactive Streamlit dashboard with filters and CSV download.
- Automated tests and GitHub Actions CI.

## Repository map
```
data/service_requests.csv       Synthetic example dataset
docs/data_dictionary.md         Field definitions and KPI rules
src/analyze_fm.py               Validated analytics and report exports
src/dashboard.py                Interactive Streamlit dashboard
tests/test_analysis.py          Automated unit tests
outputs/                        Generated reports (not committed)
.github/workflows/ci.yml        Continuous integration
requirements.txt                Python dependencies
```

## Quick start
Use Python 3.10+.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python -m unittest discover -s tests -v
python src/analyze_fm.py
streamlit run src/dashboard.py
```

The analysis command reads `data/service_requests.csv` and writes its outputs to `outputs/`. Custom paths are supported:

```bash
python src/analyze_fm.py --data data/service_requests.csv --output outputs
```

## KPI methodology
| KPI | Calculation / treatment |
|---|---|
| Total Requests | Count of unique request IDs |
| Completed Requests | Status equals `Completed` |
| Active Backlog | All statuses except `Completed` and `Cancelled` |
| SLA Compliance | Completed requests within SLA ÷ completed requests with valid SLA and resolution duration |
| Average Resolution | Mean resolution hours for completed requests with a recorded duration |
| Median Resolution | Median resolution hours for completed requests with a recorded duration |
| Repeat Request Rate | True repeat flags ÷ records with a valid repeat flag |
| Cancelled Requests | Status equals `Cancelled`; retained in source but excluded from SLA denominator |

**Important:** SLA compliance is not calculated on open or cancelled requests. Missing duration values are not silently treated as zero. A repeat flag is supplied as synthetic data; it is not inferred from real addresses.

## Outputs
The pipeline exports KPI summary, data-quality checks, performance by zone/category/team/priority, monthly trend, root-cause Pareto table, and charts for monthly request volume, root causes and team SLA performance.

## Suggested next enhancements
1. Power BI semantic model and DAX measures.
2. Repeat-request detection using address + service category + 7-day window (with privacy-safe synthetic identifiers).
3. Backlog ageing bands and SLA risk alerts.
4. Statistical process control and Pareto drill-down.
5. Integration with an approved CMMS export.

## Author
Youssef Mohamed | Facility Management Operations, Data Analysis & Quality Control
