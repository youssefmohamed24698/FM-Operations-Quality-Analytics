// Power BI Power Query starter
// Create a Blank Query, open Advanced Editor, paste this code, and name it FactRequests.
// Update the file path if your CSV is stored elsewhere.
let
    Source = Csv.Document(
        File.Contents("data/service_requests.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers,{
        {"request_id", type text},
        {"created_at", type datetime},
        {"closed_at", type datetime},
        {"request_type", type text},
        {"channel", type text},
        {"zone", type text},
        {"service_category", type text},
        {"priority", type text},
        {"status", type text},
        {"operating_team", type text},
        {"sla_hours", type number},
        {"first_response_hours", type number},
        {"resolution_hours", type number},
        {"customer_rating", type number},
        {"repeat_within_7d", type logical},
        {"root_cause", type text}
    }),
    AddMonth = Table.AddColumn(Types, "Created Month", each Date.StartOfMonth(Date.From([created_at])), type date),
    AddIsCompleted = Table.AddColumn(AddMonth, "Is Completed", each [status] = "Completed", type logical),
    AddIsCancelled = Table.AddColumn(AddIsCompleted, "Is Cancelled", each [status] = "Cancelled", type logical),
    AddIsActive = Table.AddColumn(AddIsCancelled, "Is Active", each [status] <> "Completed" and [status] <> "Cancelled", type logical),
    AddSLAEligible = Table.AddColumn(AddIsActive, "SLA Eligible", each [status] = "Completed" and [resolution_hours] <> null and [sla_hours] <> null and [sla_hours] > 0, type logical),
    AddWithinSLA = Table.AddColumn(AddSLAEligible, "Within SLA", each if [SLA Eligible] then [resolution_hours] <= [sla_hours] else null, type nullable logical)
in
    AddWithinSLA
