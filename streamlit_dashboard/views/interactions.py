# -*- coding: utf-8 -*-
"""Page 3 - Risk Interactions & Numeric Drivers."""
from __future__ import annotations

import streamlit as st

from utils import charts
from utils.data import (
    EXPERIENCE_ORDER,
    MATURITY_ORDER,
    PHASE_ORDER,
    get_filtered_df,
)
from utils.theme import card_header, insight, section_header

PLOT_CONFIG = {"displayModeBar": False}


def render() -> None:
    df = get_filtered_df()
    if df.empty:
        st.warning("No projects match the filters. Adjust the filter selection in the toolbar.")
        return

    actions = section_header(
        "Risk Interactions & Numeric Drivers",
        "Combination of factors and project size",
        help="How factors reinforce each other: complexity, timeline, maturity, and team experience.",
    )
    actions.badge("Multivariate", icon=":material/hub:", color="primary")

    r1 = st.columns([1.25, 1], gap="medium")
    with r1[0]:
        with st.container(border=True, height="stretch"):
            card_header(
                "Avg Complexity Score by Project Type & Risk Level",
                "Grouped bar chart · scale 1-10",
            )
            st.plotly_chart(charts.complexity_grouped_bar(df, 350), theme=None, config=PLOT_CONFIG)
    with r1[1]:
        with st.container(border=True, height="stretch"):
            card_header(
                "Critical Share Map: Maturity × Team Experience",
                "Heatmap of Critical percentage per cell",
            )
            st.plotly_chart(
                charts.heatmap_matrix(
                    df,
                    "Organizational Process Maturity",
                    "Team Experience Level",
                    value="critical",
                    row_order=MATURITY_ORDER,
                    col_order=EXPERIENCE_ORDER,
                    height=350,
                ),
                theme=None,
                config=PLOT_CONFIG,
            )

    st.write("")
    r2 = st.columns([1.25, 1], gap="medium")
    with r2[0]:
        with st.container(border=True, height="stretch"):
            card_header(
                "Complexity vs Timeline Distribution",
                "Sample up to 1,500 projects · color = Risk Level",
            )
            st.plotly_chart(charts.scatter_risk(df, 350), theme=None, config=PLOT_CONFIG)
    with r2[1]:
        with st.container(border=True, height="stretch"):
            card_header(
                "Critical Share by Documentation Quality",
                "Poor 24.1% vs Excellent 15.3% (Critical)",
            )
            st.plotly_chart(
                charts.share_bar(df, "Documentation Quality", None, 350),
                theme=None,
                config=PLOT_CONFIG,
            )

    st.write("")
    r3 = st.columns(2, gap="medium")
    with r3[0]:
        with st.container(border=True, height="stretch"):
            card_header(
                "Critical Share by Project Phase",
                "Execution 26.2% vs Planning 13.0% (Critical)",
            )
            st.plotly_chart(
                charts.share_bar(df, "Project Phase", PHASE_ORDER, 330),
                theme=None,
                config=PLOT_CONFIG,
            )
    with r3[1]:
        with st.container(border=True, height="stretch"):
            card_header(
                "Critical Share by Industry Volatility",
                "High volatility raises Critical risk",
            )
            st.plotly_chart(
                charts.share_bar(df, "Industry Volatility", None, 330),
                theme=None,
                config=PLOT_CONFIG,
            )

    insight(
        "Factor combinations amplify risk: high complexity + high turnover, or high complexity + Junior teams. "
        "Excellent stakeholder engagement 9.2% Critical vs Poor 24.6%; Poor documentation 24.1% vs "
        "Excellent 15.3%; Execution phase 26.2% Critical vs Planning 13.0%. Use this page to prioritize interventions."
    )
