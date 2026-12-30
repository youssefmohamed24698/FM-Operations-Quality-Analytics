# Data Dictionary

The file `data/service_requests.csv` contains generated demonstration records only.

| Field | Description |
|---|---|
| request_id | Unique synthetic service-request identifier |
| created_at | Request creation timestamp |
| closed_at | Closure timestamp; blank for non-completed requests |
| request_type | Complaint or Quality Observation |
| channel | Intake channel |
| zone | Synthetic operational zone |
| service_category | Service discipline/category |
| priority | Operational priority |
| status | Completed, In Process, Under Resolution, Requires Work or Cancelled |
| operating_team | Synthetic responsible team |
| sla_hours | Target resolution time in hours |
| first_response_hours | Hours from creation to first response |
| resolution_hours | Hours from creation to closure; blank when not completed |
| customer_rating | Synthetic satisfaction rating from 1 to 5; may be blank |
| repeat_within_7d | Whether the record is flagged as a repeat within 7 days |
| root_cause | Synthetic root-cause classification |

## Important interpretation notes
- SLA hours vary by priority and service category in the generated sample.
- `Completed` is the only status treated as closed for the completion KPI.
- Cancelled records remain in the source but are excluded from SLA compliance.
- `repeat_within_7d` is a supplied synthetic flag; it is not inferred by matching real addresses.
- Blank closure and resolution values are expected for open requests.
