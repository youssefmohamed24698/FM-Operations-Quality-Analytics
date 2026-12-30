# Power BI Starter Guide

This folder contains a starter Power Query transformation and DAX measures. It is source material for building a native Power BI report; it is not a compiled `.pbix` file.

## 1. Import the data
1. Open Power BI Desktop.
2. Select **Get Data → Text/CSV** and select `data/service_requests.csv`.
3. Open **Transform Data**.
4. Alternatively, create a Blank Query and paste `powerbi/PowerQuery.m` into Advanced Editor. Update the file path to the location of the CSV on your machine.
5. Name the resulting table `FactRequests`.

## 2. Create a date table
Create a new table using this DAX:

```dax
Date =
ADDCOLUMNS(
    CALENDAR(
        MIN(FactRequests[created_at]),
        MAX(FactRequests[created_at])
    ),
    "Year", YEAR([Date]),
    "Month Number", MONTH([Date]),
    "Month", FORMAT([Date], "MMM"),
    "Year Month", FORMAT([Date], "YYYY-MM")
)
```

Create a relationship from `Date[Date]` to the date-only equivalent of `FactRequests[created_at]`. If using the timestamp column, add a date-only column in Power Query first and relate that field to `Date[Date]`. Mark the Date table as the model's date table.

## 3. Add measures
Copy measures from `powerbi/Measures.dax` into the model. The measures assume the fact table is named `FactRequests` and the date table is named `Date`.

## 4. Suggested report pages
### Executive Overview
- Cards: Total Requests, Completed Requests, Active Backlog, SLA Compliance %, Average Resolution.
- Line chart: monthly request trend.
- Bar chart: requests by service category.
- Bar chart: SLA Compliance by operating team.
- Slicers: Date, Zone, Priority, Request Type.

### Operations Performance
- Matrix: Zone × Service Category with request volume, completed count and SLA compliance.
- Bar chart: team SLA compliance.
- Trend: average resolution hours by month.
- Table: operational performance detail.

### Quality & Root Cause
- Pareto chart: requests by root cause and cumulative percentage.
- Cards: Repeat Requests, Repeat Request Rate %, Average Customer Rating.
- Bar chart: repeat requests by service category.
- Table: root cause, category, zone and team.

### Backlog Monitoring
- Cards: Active Backlog and overdue open requests (only after a reliable due-date rule is defined).
- Table: request ID, priority, zone, category, status, age.
- Ageing bands: 0–1 day, 2–3 days, 4–7 days, over 7 days.

## 5. KPI governance
- SLA Compliance denominator: completed requests with a positive SLA target and recorded resolution duration only.
- Cancelled requests are excluded from SLA compliance.
- Active backlog excludes Completed and Cancelled.
- Missing durations remain blank; never replace them with zero.
- The synthetic repeat flag is provided in the dataset; it is not calculated by matching real customer addresses.
- The dataset is for demonstration only and must not be represented as actual company performance.

## 6. Validation before publication
Reconcile Power BI totals against the Python output files in `outputs/`. Validate filter behavior, date relationships, blank values, and SLA denominators before publishing a report.
