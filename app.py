"""NHIA Community Analytics Dashboard – main entry point."""

import streamlit as st

st.set_page_config(
    page_title="NHIA Community Analytics",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Sidebar branding ────────────────────────────────────────────────────────
st.sidebar.title("NHIA Community Analytics")
st.sidebar.caption("National Health Insurance Authority — Ghana")
st.sidebar.markdown("---")

# ── Landing page ────────────────────────────────────────────────────────────
st.title("NHIA Community Analytics Dashboard")
st.markdown(
    """
    Welcome to the **NHIA Community Analytics** platform.  This dashboard
    provides insights into health insurance enrollment, claims processing,
    and healthcare utilization across Ghana's regions and districts.

    ### Navigate using the sidebar

    | Page | Description |
    |------|-------------|
    | **Overview** | High-level KPIs and national trends |
    | **Enrollment** | Membership enrollment & coverage analysis |
    | **Claims** | Claims submission, approval & cost analysis |
    | **Utilization** | Health service utilization & disease burden |
    | **Facilities** | Facility directory and regional distribution |

    ---
    *Data shown is **synthetic** and generated for demonstration purposes.*
    """
)
