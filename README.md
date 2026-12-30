# FM Operations & Quality Analytics

[![Python analytics checks](https://github.com/youssefmohamed24698/FM-Operations-Quality-Analytics/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/youssefmohamed24698/FM-Operations-Quality-Analytics/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A practical, reproducible analytics project for Facility Management (FM) service requests. It demonstrates how operational data can be transformed into quality checks, service-level KPIs, workload analysis, root-cause summaries, and an interactive management dashboard.

**Data integrity:** the included 420-row dataset is synthetic. It contains no TMG, Madinaty, customer, resident, employee, or confidential operational records. All resulting metrics are illustrative and must not be presented as real business performance.

## What the project does

- Validates required fields, unique request IDs, timestamps, and numeric measures.
- Separates completed, cancelled, and active-backlog requests.
- Calculates SLA compliance only for completed requests with a positive SLA target and a recorded resolution duration.
- Reports average and median response/resolution durations without silently replacing missing values with zero.
- Breaks performance down by zone, service category, operating team, and priority.
- Produces monthly workload and root-cause Pareto outputs.
- Exports CSV summaries and PNG charts.
- Provides an interactive Streamlit dashboard with filters and CSV download.
- Includes Power Query (M), DAX starter measures, and a Power BI assembly guide.
- Runs automated tests and the analytics pipeline through GitHub Actions.

## Quick start

Use Python 3.10 or newer.

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python -m unittest discover -s tests -v
python src/analyze_fm.py
streamlit run src/dashboard.py
```

The analysis reads `data/service_requests.csv` and writes generated files to `outputs/`. Custom paths are supported:

```bash
python src/analyze_fm.py --data path/to/requests.csv --output path/to/outputs
```

## KPI rules

| KPI | Definition |
| --- | --- |
| Total requests | Count of unique request IDs in the source dataset. |
| Completed requests | Requests whose status is exactly `Completed`. |
| Active backlog | Requests that are neither `Completed` nor `Cancelled`. |
| SLA eligible closures | Completed requests with a positive SLA target and a recorded resolution duration. |
| SLA compliance | Eligible closures resolved within their SLA target / all eligible closures. |
| Average / median resolution | Completed requests with a recorded resolution duration only. |
| Repeat request rate | Mean of the supplied synthetic repeat-within-7-days flag, excluding missing flags. |

See [the data dictionary and KPI rules](docs/data_dictionary.md) and [the KPI glossary](docs/KPI_GLOSSARY.md) for details and caveats.

## Power BI

The `powerbi/` folder contains Power Query and DAX starter files. Follow [the Power BI guide](docs/POWER_BI_GUIDE.md) to build the model and report in Power BI Desktop.

**There is no compiled `.pbix` file in this repository.** The supplied files are implementation starters, not a finished Power BI report.

## Repository map

```text
data/                 Synthetic example dataset
docs/                 Data dictionary, KPI glossary, project status, Power BI guide
outputs/              Generated reports (not committed)
powerbi/              Power Query M and DAX starter measures
src/analyze_fm.py     Validation, KPI calculations, exports, charts
src/dashboard.py      Streamlit dashboard
tests/                Automated unit tests
.github/workflows/    GitHub Actions CI
```

## Contributing

Issues and pull requests are welcome. Start with an issue or a task labelled `good first issue`, read [CONTRIBUTING.md](CONTRIBUTING.md), and keep changes focused and testable.

**Privacy rule:** contribute synthetic or properly anonymized data only. Never upload real customer, resident, employee, supplier, site, or company-confidential records, credentials, or private exports.

## Project status and limitations

This is an open-source portfolio/demo project, not a production FM system. It has no live CAFM/CMMS integration, authentication, or connection to company databases. KPI definitions are examples and should be adapted and approved before operational use.

- [Project status and verification](docs/PROJECT_STATUS.md)
- [Contribution guide](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [MIT License](LICENSE)

## Author

Youssef Mohamed — Facility Management Operations, Data Analysis & Quality Control.
