# -*- coding: utf-8 -*-
"""Tema visual PM Porto: palet cream-red-green + tipografi Poppins."""
from __future__ import annotations

import streamlit as st

RED = "#D81919"
DARK = "#1F1F1F"
MUTED = "#666666"
BORDER = "#E5DCCB"
CREAM = "#FBF6EC"
LIGHT_RED = "#FCE9E7"
GREEN = "#2F7D4F"

RISK_ORDER = ["Low", "Medium", "High", "Critical"]
RISK_COLORS = {
    "Low": GREEN,
    "Medium": "#D9A441",
    "High": "#D97B29",
    "Critical": RED,
}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

.stApp { background-color: #FBF6EC; }
[data-testid="stHeader"] { background: rgba(251, 246, 236, 0.86); backdrop-filter: blur(6px); }
section[data-testid="stSidebar"] { background-color: #FFFFFF; border-right: 1px solid #E5DCCB; }
.insight-box, .card-title, .section-title {
    font-family: 'Poppins', 'Segoe UI', sans-serif;
}
.insight-box {
    background: #FCE9E7; border-left: 4px solid #D81919; padding: 12px 16px;
    border-radius: 8px; color: #7A1A12; font-size: 14px; line-height: 1.55;
    margin-top: 6px;
}
.insight-box b { font-weight: 600; }
.panel-title { font-family: 'Poppins', 'Segoe UI', sans-serif; font-weight: 600; font-size: 17px; color: #1F1F1F; margin-bottom: 4px; }
div[data-testid="stMetric"] { border-radius: 0.75rem; }
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border-color: #E5DCCB;
    border-radius: 0.75rem;
}
div[data-testid="stPopoverBody"] { background: #FFFFFF; }
.stTabs [data-baseweb="tab-list"] { gap: 6px; }
</style>
"""


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def insight(text: str) -> None:
    st.markdown(f'<div class="insight-box">💡 <b>Insight:</b> {text}</div>', unsafe_allow_html=True)


def section_header(title: str, caption: str | None = None, *, help: str | None = None):
    """Nimbus-style section header; returns a right-aligned container for actions."""
    with st.container(horizontal=True, vertical_alignment="center"):
        with st.container(gap=None):
            st.subheader(title, help=help, anchor=False)
            if caption:
                st.caption(caption)
        actions = st.container(
            horizontal=True,
            horizontal_alignment="right",
            vertical_alignment="center",
            width="content",
        )
    return actions


def card_header(title: str, caption: str | None = None, *, help: str | None = None):
    """Card title row; returns right-aligned control container (Nimbus pattern)."""
    with st.container(horizontal=True, vertical_alignment="center", gap="small"):
        with st.container(gap=None):
            st.markdown(f"**{title}**", help=help)
            if caption:
                st.caption(caption)
        controls = st.container(
            horizontal=True,
            horizontal_alignment="right",
            vertical_alignment="center",
            width="content",
        )
    return controls
