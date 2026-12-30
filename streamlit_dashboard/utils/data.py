# -*- coding: utf-8 -*-
"""Data loading, global filters, and number formatting."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR.parent / "project_risk_dashboard.csv"

RISK_ORDER = ["Low", "Medium", "High", "Critical"]
MATURITY_ORDER = ["Ad-hoc", "Managed", "Defined", "Optimizing"]
EXPERIENCE_ORDER = ["Junior", "Mixed", "Senior", "Expert"]
TECH_ORDER = ["New", "Familiar", "Expert"]
PHASE_ORDER = ["Initiation", "Planning", "Execution", "Monitoring", "Closure"]

# (session_state key, toolbar label, dataframe column, display order)
FILTER_SPECS: list[tuple[str, str, str, list[str] | None]] = [
    ("f_risk", "Risk Level", "Risk Level", RISK_ORDER),
    ("f_type", "Project Type", "Project Type", None),
    ("f_phase", "Project Phase", "Project Phase", PHASE_ORDER),
    ("f_method", "Methodology", "Methodology Used", None),
    ("f_maturity", "Organizational Maturity", "Organizational Process Maturity", MATURITY_ORDER),
    ("f_exp", "Team Experience", "Team Experience Level", EXPERIENCE_ORDER),
    ("f_tech", "Technology Familiarity", "Technology Familiarity", TECH_ORDER),
]
FILTER_KEYS = [spec[0] for spec in FILTER_SPECS]


@st.cache_data(show_spinner="Loading dataset...")
def load_raw() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["Risk Level"] = pd.Categorical(df["Risk Level"], categories=RISK_ORDER, ordered=True)
    return df


def filter_options(col: str, order: list[str] | None) -> list[str]:
    df = load_raw()
    uniques = df[col].dropna().astype(str).unique().tolist()
    if order:
        return [o for o in order if o in uniques]
    return sorted(uniques)


def selected(key: str) -> list[str]:
    value = st.session_state.get(key)
    return list(value) if value else []


def get_filtered_df() -> pd.DataFrame:
    df = load_raw().copy()
    for key, _label, col, _order in FILTER_SPECS:
        vals = selected(key)
        if vals:
            df = df[df[col].astype(str).isin(vals)]
    return df


def filter_summary() -> str:
    parts = []
    for key, label, _col, _order in FILTER_SPECS:
        vals = selected(key)
        if vals:
            parts.append(f"{label}: {', '.join(vals)}")
    if not parts:
        return "All segments shown"
    return "Active filters · " + " · ".join(parts)


# --------------------------------------------------------------------------
# FORMATTING (English style: 4,000 / 45.0% / 6.19)
# --------------------------------------------------------------------------
def fmt_int(x: float) -> str:
    return f"{x:,.0f}"


def fmt_pct(x: float, dec: int = 1) -> str:
    return f"{x:,.{dec}f}%"


def fmt_num(x: float, dec: int = 2) -> str:
    return f"{x:,.{dec}f}"


def fmt_usd(x: float) -> str:
    if x >= 1_000_000:
        return f"${x / 1_000_000:.2f}M"
    return f"${x:,.0f}"


def fmt_signed(x: float, dec: int = 1, unit: str = "") -> str:
    s = f"{x:+,.{dec}f}"
    return f"{s} {unit}".rstrip()


def fmt_pts(x: float, dec: int = 1) -> str:
    return fmt_signed(x, dec, "pts")
