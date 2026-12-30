# -*- coding: utf-8 -*-
"""Page 1 - Overview."""
from __future__ import annotations

import streamlit as st

from utils import charts
from utils.data import (
    fmt_int,
    fmt_num,
    fmt_pct,
    fmt_pts,
    fmt_signed,
    fmt_usd,
    get_filtered_df,
    load_raw,
)
from utils.theme import card_header, insight, section_header

PLOT_CONFIG = {"displayModeBar": False}


def render() -> None:
    df = get_filtered_df()
    if df.empty:
        st.warning("No projects match the filters. Adjust the filter selection in the toolbar.")
        return

    raw = load_raw()
    n = len(df)
    pct_hc = df["Risk Level"].isin(["High", "Critical"]).mean() * 100
    pct_crit = (df["Risk Level"] == "Critical").mean() * 100
    avg_cx = df["Complexity Score"].mean()
    avg_tl = df["Estimated Timeline Months"].mean()
    avg_budget = df["Project Budget USD"].mean()

    base_hc = raw["Risk Level"].isin(["High", "Critical"]).mean() * 100
    base_crit = (raw["Risk Level"] == "Critical").mean() * 100
    base_cx = raw["Complexity Score"].mean()
    base_tl = raw["Estimated Timeline Months"].mean()
    base_budget = raw["Project Budget USD"].mean()

    actions = section_header(
        "Project Risk Profile",
        "Risk distribution and average project size summary",
        help="Risk distribution and average project size summary. All figures follow the global filters.",
    )
    actions.badge("Target: Risk Level", icon=":material/target:", color="red")

    k1, k2, k3, k4, k5, k6 = st.columns(6, gap="small")
    with k1:
        st.metric(
            "Total Projects",
            fmt_int(n),
            delta=f"{n - len(raw):+,.0f}",
            delta_color="off",
            delta_arrow="off",
            delta_description="vs all projects",
            icon=":material/folder_open:",
            border=True,
            height=150,
        )
    with k2:
        st.metric(
            "High + Critical",
            fmt_pct(pct_hc),
            delta=fmt_pts(pct_hc - base_hc),
            delta_color="inverse",
            delta_description="vs all projects",
            icon=":material/warning:",
            border=True,
            height=150,
            help="Share of High or Critical risk projects.",
        )
    with k3:
        st.metric(
            "Critical Share",
            fmt_pct(pct_crit),
            delta=fmt_pts(pct_crit - base_crit),
            delta_color="inverse",
            delta_description="vs all projects",
            icon=":material/error:",
            border=True,
            height=150,
            help="Share of projects with Critical Risk Level.",
        )
    with k4:
        st.metric(
            "Avg Complexity",
            fmt_num(avg_cx, 2),
            delta=fmt_pts(avg_cx - base_cx, 2),
            delta_color="off",
            delta_arrow="off",
            delta_description="vs all projects",
            icon=":material/account_tree:",
            border=True,
            height=150,
            help="Average Complexity Score (scale 1-10).",
        )
    with k5:
        st.metric(
            "Avg Timeline",
            fmt_num(avg_tl, 1),
            delta=fmt_signed(avg_tl - base_tl, 1, "mo"),
            delta_color="off",
            delta_arrow="off",
            delta_description="vs all projects",
            icon=":material/schedule:",
            border=True,
            height=150,
            help="Average Estimated Timeline Months.",
        )
    with k6:
        st.metric(
            "Avg Budget",
            fmt_usd(avg_budget),
            delta=fmt_signed((avg_budget - base_budget) / 1_000_000, 2, "M"),
            delta_color="off",
            delta_arrow="off",
            delta_description="vs all projects",
            icon=":material/payments:",
            border=True,
            height=150,
            help="Average Project Budget USD per project.",
        )

    st.write("")
    left, right = st.columns([1.05, 1.95], gap="medium")
    with left:
        with st.container(border=True, height="stretch"):
            card_header("Risk Level Distribution", "Composition of 4 risk classes · ordered Low → Critical")
            st.plotly_chart(charts.donut_risk(df, n), theme=None, config=PLOT_CONFIG)
    with right:
        with st.container(border=True, height="stretch"):
            card_header("Risk Level Composition by Project Type", "100% stacked · share per project type")
            st.plotly_chart(
                charts.stacked_share(df, "Project Type", None, 330),
                theme=None,
                config=PLOT_CONFIG,
            )

    st.write("")
    b1, b2, b3 = st.columns(3, gap="medium")
    with b1:
        with st.container(border=True, height="stretch"):
            card_header("Avg Timeline", "Estimated timeline per Risk Level (months)")
            st.plotly_chart(
                charts.mean_bar(df, "Estimated Timeline Months", 260),
                theme=None,
                config=PLOT_CONFIG,
            )
    with b2:
        with st.container(border=True, height="stretch"):
            card_header("Avg Team Turnover", "Team turnover per Risk Level")
            st.plotly_chart(
                charts.mean_bar(df, "Team Turnover Rate", 260, fmt="pct"),
                theme=None,
                config=PLOT_CONFIG,
            )
    with b3:
        with st.container(border=True, height="stretch"):
            card_header("Avg External Dependencies", "External dependencies count per Risk Level")
            st.plotly_chart(
                charts.mean_bar(df, "External Dependencies Count", 260),
                theme=None,
                config=PLOT_CONFIG,
            )

    st.write("")
    with st.container(border=True):
        card_header(
            "Risk Proportion by Organizational Process Maturity",
            "More mature processes → smaller Critical risk share",
        )
        st.plotly_chart(
            charts.stacked_share(df, "Organizational Process Maturity", ["Ad-hoc", "Managed", "Defined", "Optimizing"], 300),
            theme=None,
            config=PLOT_CONFIG,
        )

    insight(
        "As Risk Level rises, timelines lengthen (14.9 → 20.5 months), turnover increases (23% → 35%), "
        "and external dependencies grow (2.6 → 3.9). R&D is the riskiest: 69.2% of its projects are High + Critical. "
        "Ad-hoc organizations record 42.9% Critical vs only 6.3% for Optimizing."
    )
