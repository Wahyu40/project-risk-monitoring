# -*- coding: utf-8 -*-
"""Plotly chart builders with Poppins styling and the PM Porto risk palette."""
from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from .data import (
    RISK_ORDER,
    fmt_int,
    fmt_num,
    fmt_pct,
    fmt_usd,
)
from .theme import DARK, RED, RISK_COLORS

FONT_FAMILY = "Poppins, 'Segoe UI', sans-serif"


def base_layout(fig: go.Figure, height: int = 330, legend: bool = False) -> go.Figure:
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FONT_FAMILY, color=DARK, size=12),
        margin=dict(l=10, r=10, t=8, b=8),
        height=height,
        showlegend=legend,
        legend=dict(
            orientation="h", y=-0.16, x=0, font=dict(size=11, family=FONT_FAMILY), traceorder="normal"
        ),
        hoverlabel=dict(bgcolor="white", font_size=12, font_family=FONT_FAMILY),
    )
    fig.update_yaxes(gridcolor="#EFE6D6", zeroline=False, tickfont=dict(family=FONT_FAMILY))
    fig.update_xaxes(zeroline=False, tickfont=dict(family=FONT_FAMILY))
    return fig


def donut_risk(df: pd.DataFrame, total: int) -> go.Figure:
    counts = df["Risk Level"].value_counts().reindex(RISK_ORDER).fillna(0)
    fig = go.Figure(
        go.Pie(
            labels=RISK_ORDER,
            values=counts.values,
            hole=0.58,
            sort=False,
            marker=dict(
                colors=[RISK_COLORS[r] for r in RISK_ORDER],
                line=dict(color="#FFFFFF", width=2),
            ),
            textinfo="percent",
            textfont=dict(size=12, color="#FFFFFF", family=FONT_FAMILY),
            hovertemplate="%{label}: %{value:,.0f} projects (%{percent})<extra></extra>",
        )
    )
    fig.update_layout(
        annotations=[
            dict(
                text=f"<b>{fmt_int(total)}</b><br>projects",
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(size=14, color=DARK, family=FONT_FAMILY),
            )
        ]
    )
    return base_layout(fig, height=330, legend=True)


def share_bar(
    df: pd.DataFrame,
    cat_col: str,
    order: list[str] | None,
    height: int,
    *,
    targets: tuple[str, ...] = ("Critical",),
) -> go.Figure:
    """Horizontal bar: share of target risk classes per category."""
    d = df.groupby(cat_col, observed=True)["Risk Level"].apply(lambda s: s.isin(targets).mean() * 100)
    if order:
        d = d.reindex([o for o in order if o in d.index])
    else:
        d = d.sort_values(ascending=True)
    fig = go.Figure(
        go.Bar(
            x=d.values,
            y=d.index.astype(str),
            orientation="h",
            marker_color=RED,
            text=[fmt_pct(v) for v in d.values],
            textposition="outside",
            cliponaxis=False,
            textfont=dict(family=FONT_FAMILY, size=11),
            hovertemplate="%{y}: %{x:.1f}%<extra></extra>",
        )
    )
    fig.update_xaxes(title="", showgrid=False, showticklabels=False, range=[0, max(d.max() * 1.24, 10)])
    fig.update_yaxes(title="", autorange="reversed")
    return base_layout(fig, height)


def stacked_share(
    df: pd.DataFrame,
    cat_col: str,
    order: list[str] | None,
    height: int,
) -> go.Figure:
    ct = pd.crosstab(df[cat_col], df["Risk Level"], normalize="index") * 100
    if order:
        ct = ct.reindex([o for o in order if o in ct.index])
    else:
        ct = ct.sort_index()
    ct = ct.reindex(columns=RISK_ORDER, fill_value=0)
    fig = go.Figure()
    for risk in RISK_ORDER:
        fig.add_bar(
            x=ct.index.astype(str),
            y=ct[risk].values,
            name=risk,
            marker_color=RISK_COLORS[risk],
            hovertemplate="%{x} - " + risk + ": %{y:.1f}%<extra></extra>",
        )
    fig.update_layout(barmode="stack")
    fig.update_yaxes(title="Share (%)", range=[0, 100], ticksuffix="%")
    fig.update_xaxes(title="")
    return base_layout(fig, height, legend=True)


def mean_bar(
    df: pd.DataFrame,
    value_col: str,
    height: int = 270,
    *,
    fmt: str = "num",
) -> go.Figure:
    d = df.groupby("Risk Level", observed=True)[value_col].mean().reindex(RISK_ORDER)
    texts = []
    for v in d.values:
        if fmt == "pct":
            texts.append(fmt_pct(v * 100))
        elif fmt == "usd":
            texts.append(fmt_usd(v))
        else:
            texts.append(fmt_num(v, 2 if value_col == "Complexity Score" else 1))
    fig = go.Figure(
        go.Bar(
            x=RISK_ORDER,
            y=d.values,
            marker_color=[RISK_COLORS[r] for r in RISK_ORDER],
            text=texts,
            textposition="outside",
            cliponaxis=False,
            textfont=dict(family=FONT_FAMILY, size=11),
            hovertemplate="%{x}: %{y:.2f}<extra></extra>",
        )
    )
    fig.update_xaxes(title="")
    fig.update_yaxes(title="", range=[0, max(d.max() * 1.28, 1e-9)])
    return base_layout(fig, height)


def heatmap_matrix(
    df: pd.DataFrame,
    row_col: str,
    col_col: str,
    *,
    value: str = "count",
    row_order: list[str] | None = None,
    col_order: list[str] | None = None,
    height: int = 340,
) -> go.Figure:
    if value == "critical":
        piv = df.pivot_table(
            index=row_col,
            columns=col_col,
            values="Risk Level",
            aggfunc=lambda s: (s == "Critical").mean() * 100,
            observed=True,
        )
        colorscale = [[0, "#F6EEDF"], [0.5, "#E8823B"], [1, RED]]
        cbar_title = "% Critical"
        hover = "%{y} × %{x}: %{z:.1f}% Critical<extra></extra>"
    else:
        piv = pd.crosstab(df[row_col], df[col_col])
        colorscale = [[0, "#F6EEDF"], [1, RED]]
        cbar_title = "Project count"
        hover = "%{y} × %{x}: %{z:,.0f} projects<extra></extra>"
    if row_order:
        piv = piv.reindex([o for o in row_order if o in piv.index])
    if col_order:
        piv = piv.reindex(columns=[o for o in col_order if o in piv.columns])
    if value == "critical":
        text = [[fmt_pct(v) if pd.notna(v) else "-" for v in row] for row in piv.values]
    else:
        text = [[fmt_int(v) for v in row] for row in piv.values]
    fig = go.Figure(
        go.Heatmap(
            z=piv.values,
            x=piv.columns.astype(str),
            y=piv.index.astype(str),
            text=text,
            texttemplate="%{text}",
            textfont=dict(size=11, color=DARK, family=FONT_FAMILY),
            colorscale=colorscale,
            showscale=True,
            colorbar=dict(title=dict(text=cbar_title, font=dict(family=FONT_FAMILY)), thickness=12),
            hovertemplate=hover,
            xgap=3,
            ygap=3,
        )
    )
    fig.update_yaxes(autorange="reversed")
    return base_layout(fig, height)


def complexity_grouped_bar(df: pd.DataFrame, height: int = 350) -> go.Figure:
    g = df.groupby(["Project Type", "Risk Level"], observed=True)["Complexity Score"].mean().reset_index()
    g["Risk Level"] = pd.Categorical(g["Risk Level"], categories=RISK_ORDER, ordered=True)
    g = g.sort_values(["Project Type", "Risk Level"])
    fig = px.bar(
        g,
        x="Project Type",
        y="Complexity Score",
        color="Risk Level",
        barmode="group",
        color_discrete_map=RISK_COLORS,
        category_orders={"Risk Level": RISK_ORDER},
    )
    fig.update_yaxes(title="Avg Complexity Score", range=[0, 10])
    fig.update_xaxes(title="Project Type")
    return base_layout(fig, height, legend=True)


def scatter_risk(df: pd.DataFrame, height: int = 350) -> go.Figure:
    sample = df.sample(n=min(1500, len(df)), random_state=42)
    fig = px.scatter(
        sample,
        x="Complexity Score",
        y="Estimated Timeline Months",
        color="Risk Level",
        color_discrete_map=RISK_COLORS,
        category_orders={"Risk Level": RISK_ORDER},
        opacity=0.65,
    )
    fig.update_traces(marker=dict(size=6, line=dict(width=0)))
    fig.update_xaxes(title="Complexity Score (1-10)")
    fig.update_yaxes(title="Estimated Timeline (months)")
    return base_layout(fig, height, legend=True)
