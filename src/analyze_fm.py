"""Reproducible Facility Management operations analytics."""
from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "data" / "service_requests.csv"
DEFAULT_OUTPUT = ROOT / "outputs"
REQUIRED = {
    "request_id", "created_at", "closed_at", "request_type", "channel",
    "zone", "service_category", "priority", "status", "operating_team",
    "sla_hours", "first_response_hours", "resolution_hours",
    "customer_rating", "repeat_within_7d", "root_cause",
}
CLOSED = "Completed"
CANCELLED = "Cancelled"


def load_data(path: str | Path = DEFAULT_DATA) -> pd.DataFrame:
    """Load the CSV, validate its schema and standardize typed columns."""
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df["request_id"].isna().any() or df["request_id"].duplicated().any():
        raise ValueError("request_id must be populated and unique.")
    for col in ("created_at", "closed_at"):
        df[col] = pd.to_datetime(df[col], errors="coerce")
    if df["created_at"].isna().any():
        raise ValueError("created_at contains missing or invalid timestamps.")
    for col in ("sla_hours", "first_response_hours", "resolution_hours", "customer_rating"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    if (df["sla_hours"].dropna() <= 0).any():
        raise ValueError("sla_hours must be positive when supplied.")
    df["status"] = df["status"].astype(str).str.strip()
    df["repeat_within_7d"] = (
        df["repeat_within_7d"].astype(str).str.strip().str.lower()
        .map({"true": True, "1": True, "yes": True, "false": False, "0": False, "no": False})
    )
    df["month"] = df["created_at"].dt.to_period("M").astype(str)
    df["is_completed"] = df["status"].eq(CLOSED)
    df["is_cancelled"] = df["status"].eq(CANCELLED)
    df["is_active"] = ~(df["is_completed"] | df["is_cancelled"])
    df["sla_eligible"] = (
        df["is_completed"] & df["resolution_hours"].notna() & df["sla_hours"].gt(0)
    )
    # Non-eligible requests stay missing so grouped SLA denominators remain valid.
    df["within_sla"] = pd.Series(pd.NA, index=df.index, dtype="boolean")
    eligible = df["sla_eligible"]
    df.loc[eligible, "within_sla"] = (
        df.loc[eligible, "resolution_hours"] <= df.loc[eligible, "sla_hours"]
    )
    return df


def kpi_summary(df: pd.DataFrame) -> pd.DataFrame:
    completed = df[df["is_completed"]]
    eligible = completed[completed["resolution_hours"].notna() & completed["sla_hours"].gt(0)]
    response = df["first_response_hours"].dropna()
    resolution = completed["resolution_hours"].dropna()
    repeats = df["repeat_within_7d"].dropna()
    metrics = [
        ("Total Requests", len(df), "requests"),
        ("Completed Requests", len(completed), "requests"),
        ("Active Backlog", int(df["is_active"].sum()), "requests"),
        ("Cancelled Requests", int(df["is_cancelled"].sum()), "requests"),
        ("SLA Eligible Closures", len(eligible), "requests"),
        ("SLA Compliance", round(eligible["within_sla"].mean() * 100, 2) if len(eligible) else 0.0, "%"),
        ("Average First Response", round(response.mean(), 2) if len(response) else None, "hours"),
        ("Average Resolution", round(resolution.mean(), 2) if len(resolution) else None, "hours"),
        ("Median Resolution", round(resolution.median(), 2) if len(resolution) else None, "hours"),
        ("Repeat Request Rate", round(repeats.mean() * 100, 2) if len(repeats) else None, "%"),
        ("Average Customer Rating", round(df["customer_rating"].mean(), 2), "out of 5"),
    ]
    return pd.DataFrame(metrics, columns=["KPI", "Value", "Unit"])


def grouped_performance(df: pd.DataFrame, dimension: str) -> pd.DataFrame:
    if dimension not in {"zone", "service_category", "operating_team", "priority"}:
        raise ValueError(f"Unsupported grouping dimension: {dimension}")
    completed = df[df["is_completed"]]
    all_counts = df.groupby(dimension, dropna=False).size().rename("total_requests")
    closed = completed.groupby(dimension, dropna=False).agg(
        completed_requests=("request_id", "count"),
        sla_eligible=("sla_eligible", "sum"),
        sla_compliant=("within_sla", "sum"),
        avg_resolution_hours=("resolution_hours", "mean"),
        median_resolution_hours=("resolution_hours", "median"),
    )
    result = all_counts.to_frame().join(closed, how="left").fillna({
        "completed_requests": 0, "sla_eligible": 0, "sla_compliant": 0
    })
    result["sla_compliance_pct"] = (
        result["sla_compliant"].div(result["sla_eligible"].replace(0, pd.NA)) * 100
    ).round(2)
    for col in ("avg_resolution_hours", "median_resolution_hours"):
        result[col] = result[col].round(2)
    return result.reset_index().sort_values("total_requests", ascending=False)


def quality_checks(df: pd.DataFrame) -> pd.DataFrame:
    checks = [
        ("Unique request IDs", int(df["request_id"].nunique()), int(len(df)), "PASS" if df["request_id"].is_unique else "FAIL"),
        ("Valid creation dates", int(df["created_at"].notna().sum()), int(len(df)), "PASS" if df["created_at"].notna().all() else "FAIL"),
        ("Completed with closure date", int((df["is_completed"] & df["closed_at"].notna()).sum()), int(df["is_completed"].sum()), "PASS" if df.loc[df["is_completed"], "closed_at"].notna().all() else "WARN"),
        ("Completed with resolution duration", int((df["is_completed"] & df["resolution_hours"].notna()).sum()), int(df["is_completed"].sum()), "PASS" if df.loc[df["is_completed"], "resolution_hours"].notna().all() else "WARN"),
        ("Valid repeat flags", int(df["repeat_within_7d"].notna().sum()), int(len(df)), "PASS" if df["repeat_within_7d"].notna().all() else "WARN"),
    ]
    return pd.DataFrame(checks, columns=["Check", "Valid Records", "Expected Records", "Status"])


def export_analysis(df: pd.DataFrame, output_dir: str | Path = DEFAULT_OUTPUT) -> list[Path]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []

    def save_csv(frame: pd.DataFrame, name: str) -> None:
        path = out / name
        frame.to_csv(path, index=False)
        outputs.append(path)

    save_csv(kpi_summary(df), "kpi_summary.csv")
    save_csv(quality_checks(df), "data_quality_checks.csv")
    for dimension in ("zone", "service_category", "operating_team", "priority"):
        save_csv(grouped_performance(df, dimension), f"performance_by_{dimension}.csv")

    monthly = df.groupby("month").agg(
        total_requests=("request_id", "count"),
        completed_requests=("is_completed", "sum"),
        active_backlog=("is_active", "sum"),
    ).reset_index()
    save_csv(monthly, "monthly_trend.csv")

    root_causes = df.groupby("root_cause").size().sort_values(ascending=False).rename("requests").reset_index()
    root_causes["cumulative_pct"] = (root_causes["requests"].cumsum() / root_causes["requests"].sum() * 100).round(2)
    save_csv(root_causes, "root_cause_pareto.csv")

    charts = [
        ("monthly_request_volume.png", monthly, "month", "total_requests", "Monthly Request Volume", "Requests"),
        ("root_cause_pareto.png", root_causes.head(8), "root_cause", "requests", "Top Root Causes", "Requests"),
    ]
    for filename, frame, x, y, title, ylabel in charts:
        fig, ax = plt.subplots(figsize=(10, 5))
        if x == "month":
            ax.plot(frame[x], frame[y], marker="o")
            ax.tick_params(axis="x", rotation=45)
        else:
            ax.barh(frame[x][::-1], frame[y][::-1])
        ax.set_title(title)
        ax.set_ylabel(ylabel)
        fig.tight_layout()
        path = out / filename
        fig.savefig(path, dpi=160)
        plt.close(fig)
        outputs.append(path)

    team = grouped_performance(df, "operating_team").dropna(subset=["sla_compliance_pct"])
    if not team.empty:
        fig, ax = plt.subplots(figsize=(9, 5))
        ax.barh(team["operating_team"][::-1], team["sla_compliance_pct"][::-1])
        ax.set_xlim(0, 100)
        ax.set_xlabel("SLA Compliance (%)")
        ax.set_title("SLA Compliance by Operating Team")
        fig.tight_layout()
        path = out / "sla_by_team.png"
        fig.savefig(path, dpi=160)
        plt.close(fig)
        outputs.append(path)
    return outputs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA, help="Input CSV path")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Output directory")
    args = parser.parse_args()
    df = load_data(args.data)
    files = export_analysis(df, args.output)
    print(f"Processed {len(df):,} requests | completed={int(df['is_completed'].sum()):,} | active backlog={int(df['is_active'].sum()):,}")
    print(f"Exported {len(files)} report files to {args.output.resolve()}")


if __name__ == "__main__":
    main()
