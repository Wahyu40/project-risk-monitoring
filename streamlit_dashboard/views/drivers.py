# -*- coding: utf-8 -*-
"""Page 2 - Risk Drivers."""
from __future__ import annotations

import streamlit as st

from utils import charts
from utils.data import (
    EXPERIENCE_ORDER,
    MATURITY_ORDER,
    RISK_ORDER,
    TECH_ORDER,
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
        "Risk Drivers: Human, Organizational & Technology Factors",
        "Risk share per category based on association strength",
        help="Categorical features with the strongest association to Risk Level based on Cramér's V.",
    )
    metric = actions.segmented_control(
        "Metric",
        ["Critical", "High + Critical"],
        default="Critical",
        required=True,
        key="driver_metric",
        label_visibility="collapsed",
        help="Choose the risk metric shown on all bars",
    )
    targets = ("Critical",) if metric != "High + Critical" else ("High", "Critical")
    metric_label = metric

    row1 = st.columns(3, gap="medium")
    row1_cards = [
        (
            "Critical Share by Organizational Process Maturity",
            "More mature process → smaller risk share",
            "Organizational Process Maturity",
            MATURITY_ORDER,
        ),
        (
            "Critical Share by Team Experience",
            "Junior 33.8% vs Expert 3.4% (Critical)",
            "Team Experience Level",
            EXPERIENCE_ORDER,
        ),
        (
            "Critical Share by Technology Familiarity",
            "New tech 33.0% vs Expert 8.0% (Critical)",
            "Technology Familiarity",
            TECH_ORDER,
        ),
    ]
    for col, (title, caption, column, order) in zip(row1, row1_cards):
        with col:
            with st.container(border=True, height="stretch"):
                card_header(title.replace("Critical Share", f"{metric_label} Share"), caption)
                st.plotly_chart(
                    charts.share_bar(df, column, order, 300, targets=targets),
                    theme=None,
                    config=PLOT_CONFIG,
                )

    row2 = st.columns(3, gap="medium")
    row2_cards = [
        (
            "Critical Share by Project Manager Experience",
            "PM Junior 25.5% vs Certified PM 6.4% (Critical)",
            "Project Manager Experience",
            None,
        ),
        (
            "Critical Share by Executive Sponsorship",
            "Weak sponsor 27.2% vs Strong 12.4% (Critical)",
            "Executive Sponsorship",
            None,
        ),
        (
            "Critical Share by Stakeholder Engagement",
            "Low 24.6% vs Excellent 9.2% (Critical)",
            "Stakeholder Engagement Level",
            None,
        ),
    ]
    for col, (title, caption, column, order) in zip(row2, row2_cards):
        with col:
            with st.container(border=True, height="stretch"):
                card_header(title.replace("Critical Share", f"{metric_label} Share"), caption)
                st.plotly_chart(
                    charts.share_bar(df, column, order, 300, targets=targets),
                    theme=None,
                    config=PLOT_CONFIG,
                )

    st.write("")
    with st.container(border=True):
        card_header(
            "Project Count: Project Type × Risk Level",
            "Heatmap of project count per type and risk class",
        )
        st.plotly_chart(
            charts.heatmap_matrix(
                df,
                "Project Type",
                "Risk Level",
                value="count",
                col_order=RISK_ORDER,
                height=350,
            ),
            theme=None,
            config=PLOT_CONFIG,
        )

    insight(
        "Organizational maturity, team experience, and technology familiarity are the three strongest categorical signals. "
        "Junior teams 33.8% Critical vs Expert 3.4%; New technology 33.0% vs Expert 8.0%; "
        "Junior PM 25.5% vs Certified PM 6.4%; weak sponsor 27.2% vs strong 12.4%. "
        "Priority Level, Contract Type, and Funding Source are not significantly associated with Risk Level."
    )
