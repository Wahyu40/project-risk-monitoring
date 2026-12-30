# -*- coding: utf-8 -*-
"""Page 4 - Project Drill-down."""
from __future__ import annotations

import streamlit as st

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
from utils.theme import card_header, section_header


def render() -> None:
    df = get_filtered_df()
    if df.empty:
        st.warning("No projects match the filters. Adjust the filter selection in the toolbar.")
        return

    raw = load_raw()
    n = len(df)
    pct_crit = (df["Risk Level"] == "Critical").mean() * 100
    avg_cx = df["Complexity Score"].mean()
    avg_budget = df["Project Budget USD"].mean()
    base_crit = (raw["Risk Level"] == "Critical").mean() * 100
    base_cx = raw["Complexity Score"].mean()
    base_budget = raw["Project Budget USD"].mean()

    actions = section_header(
        "Project List",
        "Click column headers to sort, search Project ID below",
        help="Project-level detail table for further investigation.",
    )
    actions.download_button(
        "Export CSV",
        df.to_csv(index=False).encode("utf-8"),
        file_name="project_risk_filtered.csv",
        mime="text/csv",
        icon=":material/download:",
        on_click="ignore",
        type="secondary",
    )

    k1, k2, k3, k4 = st.columns(4, gap="small")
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
            "Critical Share",
            fmt_pct(pct_crit),
            delta=fmt_pts(pct_crit - base_crit),
            delta_color="inverse",
            delta_description="vs all projects",
            icon=":material/error:",
            border=True,
            height=150,
        )
    with k3:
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
        )
    with k4:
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
        )

    st.write("")
    with st.container(border=True):
        card_header(
            "Project Table",
            "9 key columns · Complexity shown as a progress bar (scale 1-10)",
        )
        search = st.text_input(
            "Search Project ID",
            placeholder="e.g. PROJ_0001",
            key="drill_search",
            label_visibility="collapsed",
        )
        table_df = df.copy()
        if search.strip():
            table_df = table_df[
                table_df["Project ID"].str.contains(search.strip(), case=False, na=False)
            ]
        cols_show = [
            "Project ID",
            "Project Type",
            "Risk Level",
            "Complexity Score",
            "Estimated Timeline Months",
            "Project Budget USD",
            "Team Turnover Rate",
            "Organizational Process Maturity",
            "Executive Sponsorship",
        ]
        st.caption(f"Showing {fmt_int(len(table_df))} projects")
        st.dataframe(
            table_df[cols_show],
            hide_index=True,
            height=520,
            column_config={
                "Project ID": st.column_config.TextColumn("Project ID"),
                "Project Type": st.column_config.TextColumn("Project Type"),
                "Risk Level": st.column_config.TextColumn("Risk Level"),
                "Complexity Score": st.column_config.ProgressColumn(
                    "Complexity Score (1-10)",
                    min_value=0,
                    max_value=10,
                    format="%.2f",
                ),
                "Estimated Timeline Months": st.column_config.NumberColumn(
                    "Timeline (months)", format="%d"
                ),
                "Project Budget USD": st.column_config.NumberColumn(
                    "Budget (USD)", format="$%d"
                ),
                "Team Turnover Rate": st.column_config.NumberColumn(
                    "Turnover Rate", format="%.2f"
                ),
                "Organizational Process Maturity": st.column_config.TextColumn(
                    "Organizational Process Maturity"
                ),
                "Executive Sponsorship": st.column_config.TextColumn("Executive Sponsorship"),
            },
        )
