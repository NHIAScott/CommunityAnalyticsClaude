"""Facility directory and regional distribution page."""

import streamlit as st
import plotly.express as px

from src.data_loader import load_facilities

st.set_page_config(page_title="Facilities | NHIA Analytics", layout="wide")
st.title("Facility Directory & Distribution")

df = load_facilities()

regions = ["All"] + sorted(df["region"].unique().tolist())
region = st.sidebar.selectbox("Region", regions, key="fac_region")
facility_types = ["All"] + sorted(df["facility_type"].unique().tolist())
ftype = st.sidebar.selectbox("Facility Type", facility_types, key="fac_type")

filtered = df.copy()
if region != "All":
    filtered = filtered[filtered["region"] == region]
if ftype != "All":
    filtered = filtered[filtered["facility_type"] == ftype]

# ── KPIs ────────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Facilities", f"{len(filtered):,}")
c2.metric("NHIA Credentialed", f"{(filtered['nhia_credentialed'] == 'Yes').sum():,}")
c3.metric("Total Beds", f"{filtered['beds'].sum():,}")
c4.metric("Total Staff", f"{filtered['staff_count'].sum():,}")

st.markdown("---")

# ── Facility type distribution ──────────────────────────────────────────────
left, right = st.columns(2)

with left:
    st.subheader("By Facility Type")
    type_counts = filtered["facility_type"].value_counts().reset_index()
    type_counts.columns = ["facility_type", "count"]
    fig = px.pie(type_counts, values="count", names="facility_type", hole=0.4)
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("By Region")
    region_counts = filtered["region"].value_counts().reset_index()
    region_counts.columns = ["region", "count"]
    fig2 = px.bar(
        region_counts.sort_values("count", ascending=True),
        x="count", y="region", orientation="h",
        labels={"count": "Facilities", "region": "Region"},
    )
    fig2.update_layout(height=350)
    st.plotly_chart(fig2, use_container_width=True)

# ── Map ─────────────────────────────────────────────────────────────────────
st.subheader("Facility Locations")
fig3 = px.scatter_mapbox(
    filtered, lat="latitude", lon="longitude",
    color="facility_type", size="staff_count",
    hover_name="facility_name",
    hover_data=["district", "beds", "nhia_credentialed"],
    mapbox_style="open-street-map",
    zoom=5.5, center={"lat": 7.9, "lon": -1.0},
    height=500,
)
fig3.update_layout(margin=dict(l=0, r=0, t=0, b=0))
st.plotly_chart(fig3, use_container_width=True)

# ── Data table ──────────────────────────────────────────────────────────────
with st.expander("View facility directory"):
    st.dataframe(
        filtered[["facility_id", "facility_name", "facility_type", "region",
                   "district", "beds", "staff_count", "nhia_credentialed"]]
        .sort_values(["region", "district"]),
        use_container_width=True,
    )
