"""Overview page – high-level KPIs and national trends."""

import streamlit as st
import plotly.express as px

from src.data_loader import load_enrollment, load_claims, load_utilization
from src.analytics import (
    enrollment_summary,
    claims_summary,
    utilization_summary,
    enrollment_trend,
    claims_trend,
)

st.set_page_config(page_title="Overview | NHIA Analytics", layout="wide")
st.title("National Overview")

enrollment = load_enrollment()
claims = load_claims()
utilization = load_utilization()

# ── KPI cards ───────────────────────────────────────────────────────────────
e = enrollment_summary(enrollment)
c = claims_summary(claims)
u = utilization_summary(utilization)

col1, col2, col3, col4, col5, col6 = st.columns(6)
col1.metric("Active Members", f"{e['active_members']:,}")
col2.metric("Coverage Rate", f"{e['avg_coverage_rate']}%")
col3.metric("Claims Submitted", f"{c['total_submitted']:,}")
col4.metric("Approval Rate", f"{c['avg_approval_rate']}%")
col5.metric("Total Visits", f"{u['total_visits']:,}")
col6.metric("Unique Patients", f"{u['unique_patients']:,}")

st.markdown("---")

# ── Trends ──────────────────────────────────────────────────────────────────
left, right = st.columns(2)

with left:
    st.subheader("Enrollment Trend")
    et = enrollment_trend(enrollment)
    fig = px.area(
        et, x="date", y=["total_enrolled", "active_members"],
        labels={"value": "Members", "date": "Month"},
    )
    fig.update_layout(legend_title_text="", height=350)
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Claims Volume & Spend")
    ct = claims_trend(claims)
    fig = px.bar(
        ct, x="date", y="claims_submitted",
        labels={"claims_submitted": "Claims Submitted", "date": "Month"},
    )
    fig.add_scatter(
        x=ct["date"], y=ct["total_amount_ghc"] / 1e6,
        name="Spend (M GH₵)", yaxis="y2",
    )
    fig.update_layout(
        yaxis2=dict(title="Spend (M GH₵)", overlaying="y", side="right"),
        legend_title_text="", height=350,
    )
    st.plotly_chart(fig, use_container_width=True)

# ── Utilization snapshot ────────────────────────────────────────────────────
st.subheader("Monthly Visit Trend")
from src.analytics import utilization_trend
ut = utilization_trend(utilization)
fig = px.line(
    ut, x="date", y="total_visits",
    labels={"total_visits": "Total Visits", "date": "Month"},
)
fig.update_layout(height=300)
st.plotly_chart(fig, use_container_width=True)
