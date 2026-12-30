# -*- coding: utf-8 -*-
"""Project Risk Monitoring — risk monitoring dashboard (Nimbus BI-inspired Streamlit app)."""
from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from utils import data  # noqa: E402
from utils.theme import inject_css  # noqa: E402
from views import drivers, drilldown, interactions, overview, quality  # noqa: E402

st.set_page_config(
    page_title="Project Risk Monitoring",
    page_icon=":material/insights:",
    layout="wide",
)

inject_css()

st.logo(
    APP_DIR / "static" / "logo-light.svg",
    icon_image=APP_DIR / "static" / "icon.svg",
    size="large",
)

pages = [
    st.Page(
        overview.render,
        title="Overview",
        icon=":material/insights:",
        default=True,
        url_path="overview",
    ),
    st.Page(drivers.render, title="Risk Drivers", icon=":material/hub:", url_path="drivers"),
    st.Page(
        interactions.render,
        title="Risk Interactions",
        icon=":material/scatter_plot:",
        url_path="interactions",
    ),
    st.Page(
        drilldown.render,
        title="Project Drill-down",
        icon=":material/table_rows:",
        url_path="drilldown",
    ),
    st.Page(
        quality.render,
        title="Data Quality & Method",
        icon=":material/verified:",
        url_path="quality",
    ),
]
page = st.navigation(pages, position="top")


def reset_filters() -> None:
    # Bound widgets reset by assigning their keys in a callback (Nimbus pattern).
    for key in data.FILTER_KEYS:
        st.session_state[key] = []
    st.session_state["driver_metric"] = "Critical"


with st.container(horizontal=True, vertical_alignment="center"):
    with st.container(gap=None):
        st.title(page.title, icon=page.icon, anchor=False)
        summary = st.empty()
    st.button(
        "Reset",
        icon=":material/restart_alt:",
        type="tertiary",
        on_click=reset_filters,
        help="Reset all filters to the full dataset",
    )
    with st.popover("Filters", icon=":material/filter_list:", type="tertiary", width=560):
        for key, label, col, order in data.FILTER_SPECS:
            st.pills(
                label,
                data.filter_options(col, order),
                selection_mode="multi",
                key=key,
                bind="query-params",
                help="Leave empty for all data",
            )
        st.caption("Filters are saved in the URL, so you can share the current view.")

summary.caption(f"Project Risk Monitoring · {data.filter_summary()}")

page.run()
