# -*- coding: utf-8 -*-
"""Page 5 - Data Quality & Method."""
from __future__ import annotations

import streamlit as st

from utils.data import fmt_int, fmt_pct, load_raw


def render() -> None:
    raw = load_raw()
    tech_na = (raw["Technology Environment Stability"] == "Not Applicable (non-IT)").mean() * 100
    ccm_ni = (raw["Change Control Maturity"] == "Not Implemented").mean() * 100
    rmm_ni = (raw["Risk Management Maturity"] == "Not Implemented").mean() * 100

    k1, k2, k3, k4 = st.columns(4, gap="small")
    with k1:
        st.metric(
            "Duplicates & Negatives",
            "0",
            delta="Unique IDs · no negative values",
            delta_color="off",
            delta_arrow="off",
            icon=":material/check_circle:",
            border=True,
            height=150,
        )
    with k2:
        st.metric(
            "Technology Environment non-IT",
            fmt_pct(tech_na),
            delta=f"{fmt_int((raw['Technology Environment Stability'] == 'Not Applicable (non-IT)').sum())} projects",
            delta_color="off",
            delta_arrow="off",
            icon=":material/devices:",
            border=True,
            height=150,
            help="Tech Environment Stability is 100% empty for non-IT projects (structural).",
        )
    with k3:
        st.metric(
            "CCM Not Implemented",
            fmt_pct(ccm_ni),
            delta=f"{fmt_int((raw['Change Control Maturity'] == 'Not Implemented').sum())} projects",
            delta_color="off",
            delta_arrow="off",
            icon=":material/rule:",
            border=True,
            height=150,
            help="'None' values in Change Control Maturity are read as Not Implemented.",
        )
    with k4:
        st.metric(
            "RMM Not Implemented",
            fmt_pct(rmm_ni),
            delta=f"{fmt_int((raw['Risk Management Maturity'] == 'Not Implemented').sum())} projects",
            delta_color="off",
            delta_arrow="off",
            icon=":material/policy:",
            border=True,
            height=150,
            help="'None' values in Risk Management Maturity are read as Not Implemented.",
        )
