# Data Dictionary & KPI Rules

The dataset at `data/service_requests.csv` is synthetic and intended only for demonstration.

| Field | Description |
|---|---|
| request_id | Unique synthetic request identifier |
| created_at | Request creation timestamp |
| closed_at | Closure timestamp; expected for completed requests |
| request_type | Complaint or Quality Observation |
| channel | Intake channel |
| zone | Synthetic operational zone |
| service_category | Service discipline |
| priority | Low, Medium, High or Critical |
| status | Completed, In Process, Under Resolution, Requires Work or Cancelled |
| operating_team | Synthetic responsible team |
| sla_hours | Target resolution duration in hours |
| first_response_hours | Elapsed hours to first response |
| resolution_hours | Elapsed hours to closure; blank for non-completed requests |
| customer_rating | Synthetic rating from 1 to 5; may be blank |
| repeat_within_7d | Synthetic repeat indicator |
| root_cause | Synthetic root-cause classification |

## KPI inclusion rules
- Completed means status is exactly `Completed`.
- Active backlog includes every status except `Completed` and `Cancelled`.
- Cancelled requests remain visible in volume reporting but are excluded from SLA calculations.
- SLA compliance uses completed requests with both a positive SLA target and a recorded resolution duration.
- Average and median resolution use completed requests with a recorded duration.
- Repeat rate excludes records with a missing repeat flag.
- Missing durations are never converted to zero.

## Data quality checks
The pipeline checks schema completeness, unique request IDs, valid creation dates, closure-date coverage for completed records, resolution-duration coverage and repeat-flag validity. Some incomplete completed records are reported as warnings rather than silently imputed.
