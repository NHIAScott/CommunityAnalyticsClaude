"""Load and cache NHIA data for the analytics dashboard."""

import os

import pandas as pd
import streamlit as st

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


@st.cache_data
def load_enrollment() -> pd.DataFrame:
    df = pd.read_csv(os.path.join(DATA_DIR, "enrollment.csv"), parse_dates=["date"])
    return df


@st.cache_data
def load_claims() -> pd.DataFrame:
    df = pd.read_csv(os.path.join(DATA_DIR, "claims.csv"), parse_dates=["date"])
    return df


@st.cache_data
def load_utilization() -> pd.DataFrame:
    df = pd.read_csv(os.path.join(DATA_DIR, "utilization.csv"), parse_dates=["date"])
    return df


@st.cache_data
def load_facilities() -> pd.DataFrame:
    df = pd.read_csv(os.path.join(DATA_DIR, "facilities.csv"))
    return df
