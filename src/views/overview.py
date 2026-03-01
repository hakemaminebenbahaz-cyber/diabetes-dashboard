"""
Page 1 — Vue générale
Descriptive statistics, class distribution, and dataset preview.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from src.config import COLORS, TARGET_COL
from src.data.loader import get_class_counts, get_labeled, get_stats
from src.style import apply_chart_style


def _kpi_card(value: str, label: str, variant: str = "kpi-blue") -> str:
    return (
        f'<div class="kpi-card {variant}">'
        f'<div class="kpi-value">{value}</div>'
        f'<div class="kpi-label">{label}</div>'
        f'</div>'
    )


def render(df: pd.DataFrame) -> None:
    st.title("Vue générale")
    st.markdown("Aperçu global du dataset et statistiques descriptives.")

    counts   = get_class_counts(df)
    diab     = counts.get("Diabétique", 0)
    non_diab = counts.get("Non diabétique", 0)
    total    = len(df)
    rate     = diab / total if total else 0

    # ── KPI row ───────────────────────────────────────────────────────────────
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(_kpi_card(str(total), "Total patients", "kpi-blue"), unsafe_allow_html=True)
    with c2:
        st.markdown(_kpi_card(str(diab), "Diabétiques", "kpi-red"), unsafe_allow_html=True)
    with c3:
        st.markdown(_kpi_card(str(non_diab), "Non diabétiques", "kpi-green"), unsafe_allow_html=True)
    with c4:
        st.markdown(_kpi_card(f"{rate:.1%}", "Taux de diabète", "kpi-orange"), unsafe_allow_html=True)

    st.markdown("---")

    # ── Pie chart + stats ─────────────────────────────────────────────────────
    col_pie, col_stats = st.columns(2)

    with col_pie:
        st.subheader("Répartition des patients")
        fig = px.pie(
            names=list(counts.keys()),
            values=list(counts.values()),
            color=list(counts.keys()),
            color_discrete_map=COLORS,
            hole=0.5,
        )
        fig.update_traces(
            textposition="outside",
            textinfo="percent+label",
            textfont_size=13,
            marker=dict(line=dict(color="white", width=3)),
        )
        apply_chart_style(fig, height=360)
        fig.update_layout(showlegend=False, margin=dict(t=30, b=30, l=30, r=30))
        st.plotly_chart(fig, use_container_width=True)

    with col_stats:
        st.subheader("Statistiques descriptives")
        st.dataframe(get_stats(df), use_container_width=True, height=320)

    st.markdown("---")

    # ── Dataset preview ───────────────────────────────────────────────────────
    st.subheader("Aperçu du dataset")
    n = st.slider("Nombre de lignes", 5, 50, 10)
    st.dataframe(get_labeled(df).head(n), use_container_width=True)
