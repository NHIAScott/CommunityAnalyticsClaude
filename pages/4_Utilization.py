"""Health service utilization analysis page."""

import streamlit as st
import plotly.express as px

from src.data_loader import load_utilization
from src.analytics import (
    utilization_summary,
    top_diagnoses,
    utilization_by_age_gender,
    utilization_trend,
)

st.set_page_config(page_title="Utilization | NHIA Analytics", layout="wide")
st.title("Health Service Utilization")

df = load_utilization()
regions = ["All"] + sorted(df["region"].unique().tolist())

region = st.sidebar.selectbox("Region", regions, key="util_region")

# ── KPIs ────────────────────────────────────────────────────────────────────
filtered = df if region == "All" else df[df["region"] == region]
kpi = utilization_summary(filtered)

c1, c2, c3 = st.columns(3)
c1.metric("Total Visits", f"{kpi['total_visits']:,}")
c2.metric("Unique Patients", f"{kpi['unique_patients']:,}")
c3.metric("Total Referrals", f"{kpi['total_referrals']:,}")

st.markdown("---")

# ── Visit trend ─────────────────────────────────────────────────────────────
st.subheader("Monthly Visit Trend")
trend = utilization_trend(df, region)
fig = px.line(
    trend, x="date", y=["total_visits", "unique_patients"],
    labels={"value": "Count", "date": "Month"},
)
fig.update_layout(legend_title_text="", height=350)
st.plotly_chart(fig, use_container_width=True)

# ── Top diagnoses ───────────────────────────────────────────────────────────
st.subheader("Top Diagnoses")
diag = top_diagnoses(df, region)
fig2 = px.bar(
    diag, x="total_visits", y="diagnosis_category", orientation="h",
    color="referrals", color_continuous_scale="OrRd",
    labels={"total_visits": "Visits", "diagnosis_category": "Diagnosis", "referrals": "Referrals"},
)
fig2.update_layout(height=400, yaxis=dict(autorange="reversed"))
st.plotly_chart(fig2, use_container_width=True)

# ── Age-gender pyramid ─────────────────────────────────────────────────────
st.subheader("Utilization by Age Group & Gender")
age_gender = utilization_by_age_gender(df, region)

# Build pyramid: negate male values
male = age_gender[age_gender["gender"] == "Male"].copy()
female = age_gender[age_gender["gender"] == "Female"].copy()
male["total_visits"] = -male["total_visits"]

import plotly.graph_objects as go

age_order = ["0-4", "5-14", "15-24", "25-34", "35-44", "45-54", "55-64", "65+"]
male = male.set_index("age_group").reindex(age_order).reset_index()
female = female.set_index("age_group").reindex(age_order).reset_index()

fig3 = go.Figure()
fig3.add_trace(go.Bar(y=male["age_group"], x=male["total_visits"], name="Male", orientation="h", marker_color="#4A90D9"))
fig3.add_trace(go.Bar(y=female["age_group"], x=female["total_visits"], name="Female", orientation="h", marker_color="#E87C7C"))
fig3.update_layout(
    barmode="relative", height=400,
    xaxis_title="Total Visits", yaxis_title="Age Group",
    legend_title_text="",
)
st.plotly_chart(fig3, use_container_width=True)

# ── Referral trend ──────────────────────────────────────────────────────────
st.subheader("Referral Trend")
fig4 = px.area(
    trend, x="date", y="referrals",
    labels={"referrals": "Referrals", "date": "Month"},
)
fig4.update_layout(height=280)
st.plotly_chart(fig4, use_container_width=True)
