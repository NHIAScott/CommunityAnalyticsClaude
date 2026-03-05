"""Enrollment analysis page."""

import streamlit as st
import plotly.express as px

from src.data_loader import load_enrollment
from src.analytics import (
    enrollment_summary,
    enrollment_trend,
    enrollment_by_region,
)

st.set_page_config(page_title="Enrollment | NHIA Analytics", layout="wide")
st.title("Enrollment & Coverage Analysis")

df = load_enrollment()
regions = ["All"] + sorted(df["region"].unique().tolist())

# ── Filters ─────────────────────────────────────────────────────────────────
region = st.sidebar.selectbox("Region", regions, key="enroll_region")

# ── KPIs ────────────────────────────────────────────────────────────────────
filtered = df if region == "All" else df[df["region"] == region]
latest = filtered[filtered["date"] == filtered["date"].max()]
kpi = enrollment_summary(filtered)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Enrolled", f"{kpi['total_enrolled']:,}")
c2.metric("Active Members", f"{kpi['active_members']:,}")
c3.metric("Avg Coverage", f"{kpi['avg_coverage_rate']}%")
c4.metric("New Registrations", f"{kpi['new_registrations']:,}")

st.markdown("---")

# ── Trend chart ─────────────────────────────────────────────────────────────
st.subheader("Enrollment Trend")
trend = enrollment_trend(df, region)
fig = px.area(
    trend, x="date", y=["total_enrolled", "active_members"],
    labels={"value": "Members", "date": "Month"},
)
fig.update_layout(legend_title_text="", height=380)
st.plotly_chart(fig, use_container_width=True)

# ── Coverage rate trend ─────────────────────────────────────────────────────
st.subheader("Coverage Rate Trend")
fig2 = px.line(
    trend, x="date", y="coverage_rate",
    labels={"coverage_rate": "Coverage %", "date": "Month"},
)
fig2.update_layout(height=300)
st.plotly_chart(fig2, use_container_width=True)

# ── Regional comparison ─────────────────────────────────────────────────────
st.subheader("Regional Enrollment Comparison")
by_region = enrollment_by_region(df)
fig3 = px.bar(
    by_region, x="region", y="total_enrolled", color="coverage_rate",
    color_continuous_scale="Teal",
    labels={"total_enrolled": "Total Enrolled", "region": "Region", "coverage_rate": "Coverage %"},
)
fig3.update_layout(height=400)
st.plotly_chart(fig3, use_container_width=True)

# ── Data table ──────────────────────────────────────────────────────────────
with st.expander("View raw enrollment data"):
    st.dataframe(latest.sort_values("district"), use_container_width=True)
