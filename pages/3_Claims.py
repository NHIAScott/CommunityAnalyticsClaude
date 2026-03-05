"""Claims analysis page."""

import streamlit as st
import plotly.express as px

from src.data_loader import load_claims
from src.analytics import (
    claims_summary,
    claims_trend,
    claims_by_facility_type,
    claims_by_type,
)

st.set_page_config(page_title="Claims | NHIA Analytics", layout="wide")
st.title("Claims Analysis")

df = load_claims()
regions = ["All"] + sorted(df["region"].unique().tolist())

region = st.sidebar.selectbox("Region", regions, key="claims_region")

# ── KPIs ────────────────────────────────────────────────────────────────────
filtered = df if region == "All" else df[df["region"] == region]
kpi = claims_summary(filtered)

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Submitted", f"{kpi['total_submitted']:,}")
c2.metric("Approved", f"{kpi['total_approved']:,}")
c3.metric("Rejected", f"{kpi['total_rejected']:,}")
c4.metric("Approval Rate", f"{kpi['avg_approval_rate']}%")
c5.metric("Avg Processing", f"{kpi['avg_processing_days']} days")

st.markdown("---")

# ── Trend ───────────────────────────────────────────────────────────────────
st.subheader("Claims Trend")
trend = claims_trend(df, region)
fig = px.bar(
    trend, x="date", y=["claims_submitted", "claims_approved"],
    barmode="group",
    labels={"value": "Claims", "date": "Month"},
)
fig.update_layout(legend_title_text="", height=380)
st.plotly_chart(fig, use_container_width=True)

# ── Spend trend ─────────────────────────────────────────────────────────────
st.subheader("Total Spend Trend (GH₵)")
fig2 = px.area(
    trend, x="date", y="total_amount_ghc",
    labels={"total_amount_ghc": "Total Amount (GH₵)", "date": "Month"},
)
fig2.update_layout(height=300)
st.plotly_chart(fig2, use_container_width=True)

# ── Breakdowns ──────────────────────────────────────────────────────────────
left, right = st.columns(2)

with left:
    st.subheader("By Facility Type")
    by_fac = claims_by_facility_type(filtered)
    fig3 = px.pie(
        by_fac, values="total_amount_ghc", names="facility_type",
        hole=0.4,
    )
    fig3.update_layout(height=350)
    st.plotly_chart(fig3, use_container_width=True)

with right:
    st.subheader("By Claim Type")
    by_type = claims_by_type(filtered)
    fig4 = px.bar(
        by_type, x="claim_type", y="total_amount_ghc",
        color="avg_approval_rate", color_continuous_scale="RdYlGn",
        labels={"total_amount_ghc": "Spend (GH₵)", "claim_type": "Type", "avg_approval_rate": "Approval %"},
    )
    fig4.update_layout(height=350)
    st.plotly_chart(fig4, use_container_width=True)

# ── Processing time ─────────────────────────────────────────────────────────
st.subheader("Average Processing Days Trend")
fig5 = px.line(
    trend, x="date", y="avg_processing_days",
    labels={"avg_processing_days": "Avg Days", "date": "Month"},
)
fig5.update_layout(height=280)
st.plotly_chart(fig5, use_container_width=True)
