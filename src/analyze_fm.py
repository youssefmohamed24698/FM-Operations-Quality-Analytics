"""Facility Management Operations & Quality Analytics.

Run from the repository root:
    python src/analyze_fm.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "service_requests.csv"
OUTPUT_DIR = ROOT / "outputs"
REQUIRED_COLUMNS = {
    "request_id", "created_at", "closed_at", "request_type", "channel",
    "zone", "service_category", "priority", "status", "operating_team",
    "sla_hours", "first_response_hours", "resolution_hours",
    "customer_rating", "repeat_within_7d", "root_cause",
}


def load_and_validate(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df["request_id"].duplicated().any():
        raise ValueError("request_id must be unique in this demonstration dataset.")

    for col in ["created_at", "closed_at"]:
        df[col] = pd.to_datetime(df[col], errors="coerce")
    for col in ["sla_hours", "first_response_hours", "resolution_hours", "customer_rating"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["repeat_within_7d"] = (
        df["repeat_within_7d"].astype(str).str.strip().str.lower()
        .map({"true": True, "1": True, "yes": True, "false": False, "0": False, "no": False})
    )
    df["status"] = df["status"].astype(str).str.strip()
    df["month"] = df["created_at"].dt.to_period("M").astype(str)
    return df


def build_kpis(df: pd.DataFrame) -> pd.DataFrame:
    completed = df[df["status"].eq("Completed")].copy()
    eligible_sla = completed[
        completed["sla_hours"].gt(0) & completed["resolution_hours"].notna()
    ].copy()
    eligible_sla["within_sla"] = eligible_sla["resolution_hours"] <= eligible_sla["sla_hours"]

    active = ~df["status"].isin(["Completed", "Cancelled"])
    response = df["first_response_hours"].dropna()
    resolution = completed["resolution_hours"].dropna()

    metrics = [
        ("Total Requests", int(df["request_id"].nunique()), "requests"),
        ("Completed Requests", int(len(completed)), "requests"),
        ("Open Backlog", int(active.sum()), "requests"),
        ("SLA Eligible Completed", int(len(eligible_sla)), "requests"),
        ("SLA Compliance", round(eligible_sla["within_sla"].mean() * 100, 2) if len(eligible_sla) else 0, "%"),
        ("Average First Response", round(response.mean(), 2) if len(response) else 0, "hours"),
        ("Average Resolution", round(resolution.mean(), 2) if len(resolution) else 0, "hours"),
        ("Median Resolution", round(resolution.median(), 2) if len(resolution) else 0, "hours"),
        ("Repeat Request Rate", round(df["repeat_within_7d"].fillna(False).mean() * 100, 2), "%"),
        ("Average Customer Rating", round(df["customer_rating"].mean(), 2), "out of 5"),
    ]
    return pd.DataFrame(metrics, columns=["KPI", "Value", "Unit"])


def make_outputs(df: pd.DataFrame) -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    build_kpis(df).to_csv(OUTPUT_DIR / "kpi_summary.csv", index=False)

    completed = df[df["status"].eq("Completed")].copy()
    completed["within_sla"] = completed["resolution_hours"] <= completed["sla_hours"]
    team = completed.groupby("operating_team", dropna=False).agg(
        completed_requests=("request_id", "count"),
        sla_compliance_pct=("within_sla", lambda s: round(s.mean() * 100, 2)),
        avg_resolution_hours=("resolution_hours", "mean"),
    ).reset_index()
    team["avg_resolution_hours"] = team["avg_resolution_hours"].round(2)
    team.to_csv(OUTPUT_DIR / "sla_by_team.csv", index=False)

    category = df.groupby("service_category").agg(
        total_requests=("request_id", "count"),
        repeat_requests=("repeat_within_7d", lambda s: int(s.fillna(False).sum())),
    ).reset_index().sort_values("total_requests", ascending=False)
    category.to_csv(OUTPUT_DIR / "requests_by_category.csv", index=False)

    monthly = df.groupby("month").size().sort_index()
    plt.figure(figsize=(10, 5))
    monthly.plot(kind="line", marker="o")
    plt.title("Monthly Service Request Volume")
    plt.xlabel("Month")
    plt.ylabel("Requests")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_request_volume.png", dpi=160)
    plt.close()

    if not team.empty:
        plot_team = team.sort_values("sla_compliance_pct", ascending=True)
        plt.figure(figsize=(9, 5))
        plt.barh(plot_team["operating_team"], plot_team["sla_compliance_pct"])
        plt.title("SLA Compliance by Operating Team")
        plt.xlabel("SLA Compliance (%)")
        plt.xlim(0, 100)
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "sla_by_team.png", dpi=160)
        plt.close()

    plot_cat = category.sort_values("total_requests", ascending=True)
    plt.figure(figsize=(9, 5))
    plt.barh(plot_cat["service_category"], plot_cat["total_requests"])
    plt.title("Requests by Service Category")
    plt.xlabel("Requests")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "requests_by_category.png", dpi=160)
    plt.close()


def main() -> None:
    df = load_and_validate(DATA_FILE)
    make_outputs(df)
    print(f"Analysis complete. {len(df):,} synthetic records processed.")
    print(f"Outputs saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
