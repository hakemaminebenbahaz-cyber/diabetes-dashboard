"""
Page 2 — Analyse des données
Interactive charts: distributions, correlation heatmap, boxplots.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

from src.config import COLORS, FEATURE_NAMES, OUTCOME_LABELS, TARGET_COL
from src.style import apply_chart_style


def _labeled(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["Statut"] = out[TARGET_COL].map(OUTCOME_LABELS)
    return out


# ── Tab helpers ───────────────────────────────────────────────────────────────

def _tab_distributions(df: pd.DataFrame) -> None:
    labeled = _labeled(df)

    st.subheader("Distribution de chaque variable")
    selected = st.selectbox("Variable", FEATURE_NAMES, key="dist_select")

    fig = px.histogram(
        labeled, x=selected, color="Statut",
        color_discrete_map=COLORS,
        barmode="overlay", opacity=0.75, nbins=30,
        labels={"Statut": "Statut"},
    )
    apply_chart_style(fig, height=400)
    fig.update_layout(
        title=f"Distribution : {selected}",
        xaxis_title=selected,
        yaxis_title="Nombre de patients",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Toutes les variables")
    cols = st.columns(4)
    for i, feat in enumerate(FEATURE_NAMES):
        with cols[i % 4]:
            fig_mini = px.histogram(
                labeled, x=feat, color="Statut",
                color_discrete_map=COLORS,
                barmode="overlay", opacity=0.75, nbins=20,
            )
            apply_chart_style(fig_mini, height=190)
            fig_mini.update_layout(
                title=feat, showlegend=False,
                margin=dict(t=34, b=8, l=8, r=8),
                xaxis_title="", yaxis_title="",
            )
            st.plotly_chart(fig_mini, use_container_width=True)


def _tab_correlations(df: pd.DataFrame) -> None:
    corr = df.corr(numeric_only=True)

    st.subheader("Matrice de corrélation")
    fig_heat = px.imshow(
        corr, text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1, zmax=1, aspect="auto",
    )
    apply_chart_style(fig_heat, height=520)
    fig_heat.update_layout(
        title="Heatmap de corrélation",
        coloraxis_colorbar=dict(title="r", thickness=14, len=0.8),
    )
    st.plotly_chart(fig_heat, use_container_width=True)

    st.markdown("#### Corrélations avec l'Outcome (diabète)")
    corr_outcome = corr[TARGET_COL].drop(TARGET_COL).sort_values(ascending=True)
    colors_bar = [COLORS["Diabétique"] if v > 0 else COLORS["Non diabétique"]
                  for v in corr_outcome.values]
    fig_bar = go.Figure(go.Bar(
        x=corr_outcome.values,
        y=corr_outcome.index,
        orientation="h",
        marker_color=colors_bar,
        text=[f"{v:.2f}" for v in corr_outcome.values],
        textposition="outside",
    ))
    apply_chart_style(fig_bar, height=320)
    fig_bar.update_layout(
        title="Corrélation avec l'Outcome",
        xaxis_title="Coefficient de corrélation",
        xaxis=dict(range=[-0.5, 0.6]),
    )
    st.plotly_chart(fig_bar, use_container_width=True)


def _tab_boxplots(df: pd.DataFrame) -> None:
    labeled = _labeled(df)

    st.subheader("Boxplots : Diabétiques vs Non diabétiques")
    feat = st.selectbox("Variable", FEATURE_NAMES, key="box_select")

    fig = px.box(
        labeled, x="Statut", y=feat,
        color="Statut", color_discrete_map=COLORS,
        points="outliers",
        notched=True,
    )
    apply_chart_style(fig, height=420)
    fig.update_layout(
        title=f"Boxplot : {feat} par statut",
        showlegend=False,
        xaxis_title="",
    )
    fig.update_traces(marker=dict(size=4, opacity=0.5))
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Comparaison globale")
    fig_multi = make_subplots(
        rows=2, cols=4,
        subplot_titles=FEATURE_NAMES,
        vertical_spacing=0.14,
        horizontal_spacing=0.06,
    )
    for i, feature in enumerate(FEATURE_NAMES):
        row, col = divmod(i, 4)
        for outcome, label in OUTCOME_LABELS.items():
            vals = df.loc[df[TARGET_COL] == outcome, feature]
            fig_multi.add_trace(
                go.Box(
                    y=vals, name=label,
                    marker_color=COLORS[label],
                    showlegend=(i == 0),
                    legendgroup=label,
                    line=dict(width=1.5),
                ),
                row=row + 1, col=col + 1,
            )
    fig_multi.update_layout(
        height=540,
        title_text="Boxplots de toutes les variables",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(size=11),
        legend=dict(orientation="h", y=-0.08),
    )
    fig_multi.update_xaxes(showgrid=False)
    fig_multi.update_yaxes(gridcolor="#edf2fb")
    st.plotly_chart(fig_multi, use_container_width=True)


# ── Public render ─────────────────────────────────────────────────────────────

def render(df: pd.DataFrame) -> None:
    st.title("Analyse des données")
    st.markdown("Visualisations interactives pour explorer les variables du dataset.")

    tab1, tab2, tab3 = st.tabs(["📈  Distributions", "🌡️  Corrélations", "📦  Boxplots"])

    with tab1:
        _tab_distributions(df)
    with tab2:
        _tab_correlations(df)
    with tab3:
        _tab_boxplots(df)
