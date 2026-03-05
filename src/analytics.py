"""Core analytics functions for NHIA community health data."""

import pandas as pd


# ---------------------------------------------------------------------------
# Enrollment analytics
# ---------------------------------------------------------------------------

def enrollment_summary(df: pd.DataFrame) -> dict:
    """Compute high-level enrollment KPIs from the latest available month."""
    latest = df[df["date"] == df["date"].max()]
    return {
        "total_enrolled": int(latest["total_enrolled"].sum()),
        "active_members": int(latest["active_members"].sum()),
        "avg_coverage_rate": round(latest["coverage_rate"].mean(), 1),
        "new_registrations": int(latest["new_registrations"].sum()),
        "renewals": int(latest["renewals"].sum()),
        "expired": int(latest["expired_memberships"].sum()),
    }


def enrollment_trend(df: pd.DataFrame, region: str | None = None) -> pd.DataFrame:
    """Monthly enrollment trend, optionally filtered by region."""
    if region and region != "All":
        df = df[df["region"] == region]
    trend = df.groupby("date").agg(
        total_enrolled=("total_enrolled", "sum"),
        active_members=("active_members", "sum"),
        new_registrations=("new_registrations", "sum"),
        coverage_rate=("coverage_rate", "mean"),
    ).reset_index()
    trend["coverage_rate"] = trend["coverage_rate"].round(1)
    return trend


def enrollment_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Latest enrollment figures grouped by region."""
    latest = df[df["date"] == df["date"].max()]
    return latest.groupby("region").agg(
        total_enrolled=("total_enrolled", "sum"),
        active_members=("active_members", "sum"),
        coverage_rate=("coverage_rate", "mean"),
    ).reset_index().sort_values("total_enrolled", ascending=False)


# ---------------------------------------------------------------------------
# Claims analytics
# ---------------------------------------------------------------------------

def claims_summary(df: pd.DataFrame) -> dict:
    """Compute high-level claims KPIs from the latest month."""
    latest = df[df["date"] == df["date"].max()]
    return {
        "total_submitted": int(latest["claims_submitted"].sum()),
        "total_approved": int(latest["claims_approved"].sum()),
        "total_rejected": int(latest["claims_rejected"].sum()),
        "avg_approval_rate": round(latest["approval_rate"].mean(), 1),
        "total_amount_ghc": round(latest["total_amount_ghc"].sum(), 2),
        "avg_processing_days": round(latest["avg_processing_days"].mean(), 1),
    }


def claims_trend(df: pd.DataFrame, region: str | None = None) -> pd.DataFrame:
    """Monthly claims trend."""
    if region and region != "All":
        df = df[df["region"] == region]
    trend = df.groupby("date").agg(
        claims_submitted=("claims_submitted", "sum"),
        claims_approved=("claims_approved", "sum"),
        total_amount_ghc=("total_amount_ghc", "sum"),
        avg_approval_rate=("approval_rate", "mean"),
        avg_processing_days=("avg_processing_days", "mean"),
    ).reset_index()
    return trend


def claims_by_facility_type(df: pd.DataFrame) -> pd.DataFrame:
    """Claims breakdown by facility type for the latest month."""
    latest = df[df["date"] == df["date"].max()]
    return latest.groupby("facility_type").agg(
        claims_submitted=("claims_submitted", "sum"),
        claims_approved=("claims_approved", "sum"),
        total_amount_ghc=("total_amount_ghc", "sum"),
        avg_approval_rate=("approval_rate", "mean"),
    ).reset_index().sort_values("total_amount_ghc", ascending=False)


def claims_by_type(df: pd.DataFrame) -> pd.DataFrame:
    """Claims breakdown by claim type for the latest month."""
    latest = df[df["date"] == df["date"].max()]
    return latest.groupby("claim_type").agg(
        claims_submitted=("claims_submitted", "sum"),
        total_amount_ghc=("total_amount_ghc", "sum"),
        avg_approval_rate=("approval_rate", "mean"),
    ).reset_index().sort_values("total_amount_ghc", ascending=False)


# ---------------------------------------------------------------------------
# Utilization analytics
# ---------------------------------------------------------------------------

def utilization_summary(df: pd.DataFrame) -> dict:
    """High-level utilization KPIs from the latest month."""
    latest = df[df["date"] == df["date"].max()]
    return {
        "total_visits": int(latest["total_visits"].sum()),
        "unique_patients": int(latest["unique_patients"].sum()),
        "total_referrals": int(latest["referrals"].sum()),
    }


def top_diagnoses(df: pd.DataFrame, region: str | None = None) -> pd.DataFrame:
    """Top diagnoses by total visits for the latest month."""
    latest = df[df["date"] == df["date"].max()]
    if region and region != "All":
        latest = latest[latest["region"] == region]
    return latest.groupby("diagnosis_category").agg(
        total_visits=("total_visits", "sum"),
        unique_patients=("unique_patients", "sum"),
        referrals=("referrals", "sum"),
    ).reset_index().sort_values("total_visits", ascending=False)


def utilization_by_age_gender(df: pd.DataFrame, region: str | None = None) -> pd.DataFrame:
    """Utilization breakdown by age group and gender for the latest month."""
    latest = df[df["date"] == df["date"].max()]
    if region and region != "All":
        latest = latest[latest["region"] == region]
    return latest.groupby(["age_group", "gender"]).agg(
        total_visits=("total_visits", "sum"),
    ).reset_index()


def utilization_trend(df: pd.DataFrame, region: str | None = None) -> pd.DataFrame:
    """Monthly utilization trend."""
    if region and region != "All":
        df = df[df["region"] == region]
    return df.groupby("date").agg(
        total_visits=("total_visits", "sum"),
        unique_patients=("unique_patients", "sum"),
        referrals=("referrals", "sum"),
    ).reset_index()
