"""Interactive Streamlit dashboard for the synthetic FM dataset."""
from pathlib import Path
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from analyze_fm import DEFAULT_DATA, load_data, kpi_summary, grouped_performance

st.set_page_config(page_title="FM Operations Intelligence", page_icon="🏢", layout="wide")
st.title("Facility Management | Operations & Quality Intelligence")
st.caption("Portfolio demonstration • Synthetic data only • Not real customer or company records")

@st.cache_data
def get_data():
    return load_data(DEFAULT_DATA)

df = get_data()
with st.sidebar:
    st.header("Report Filters")
    zones = st.multiselect("Zone", sorted(df["zone"].dropna().unique()), default=sorted(df["zone"].dropna().unique()))
    categories = st.multiselect("Service category", sorted(df["service_category"].dropna().unique()), default=sorted(df["service_category"].dropna().unique()))
    statuses = st.multiselect("Status", sorted(df["status"].dropna().unique()), default=sorted(df["status"].dropna().unique()))
    priorities = st.multiselect("Priority", sorted(df["priority"].dropna().unique()), default=sorted(df["priority"].dropna().unique()))

filtered = df[df["zone"].isin(zones) & df["service_category"].isin(categories) & df["status"].isin(statuses) & df["priority"].isin(priorities)].copy()
kpis = kpi_summary(filtered)
metrics = {r.KPI: r.Value for r in kpis.itertuples()}
cols = st.columns(5)
for col, label in zip(cols, ["Total Requests", "Completed Requests", "Active Backlog", "SLA Compliance", "Average Resolution"]):
    value = metrics.get(label)
    suffix = "%" if label == "SLA Compliance" else (" hrs" if label == "Average Resolution" else "")
    col.metric(label, "—" if pd.isna(value) else f"{value}{suffix}")

left, right = st.columns(2)
with left:
    st.subheader("Monthly Request Trend")
    trend = filtered.groupby("month").size().rename("Requests")
    st.line_chart(trend)
with right:
    st.subheader("Requests by Service Category")
    cat = filtered.groupby("service_category").size().sort_values(ascending=False)
    st.bar_chart(cat)

left, right = st.columns(2)
with left:
    st.subheader("SLA Compliance by Operating Team")
    team = grouped_performance(filtered, "operating_team").dropna(subset=["sla_compliance_pct"]).set_index("operating_team")
    st.bar_chart(team["sla_compliance_pct"])
with right:
    st.subheader("Root Cause Distribution")
    causes = filtered.groupby("root_cause").size().sort_values(ascending=False)
    st.bar_chart(causes)

st.subheader("Operational Performance Detail")
dimension = st.selectbox("Breakdown", ["zone", "service_category", "operating_team", "priority"])
st.dataframe(grouped_performance(filtered, dimension), use_container_width=True, hide_index=True)

st.subheader("Filtered Records")
st.dataframe(filtered, use_container_width=True, hide_index=True)
st.download_button("Download filtered CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_service_requests.csv", "text/csv")
