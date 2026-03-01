"""
Page 3 — Prédiction
Medical input form + Random Forest inference with visual result.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.config import COLORS, FEATURE_LABELS, FEATURE_NAMES, FEATURE_RANGES, TARGET_COL
from src.models.trainer import ModelBundle, predict
from src.style import apply_chart_style


def _result_banner(prediction: int, confidence: float) -> None:
    if prediction == 1:
        st.markdown(
            f'<div class="prediction-box risk">'
            f'<span class="pred-icon">⚠️</span>'
            f'<div>'
            f'<div class="pred-title">Risque de diabète détecté</div>'
            f'<div class="pred-sub">Le modèle estime une probabilité élevée — Confiance : {confidence:.1%}</div>'
            f'</div></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="prediction-box no-risk">'
            f'<span class="pred-icon">✅</span>'
            f'<div>'
            f'<div class="pred-title">Pas de diabète détecté</div>'
            f'<div class="pred-sub">Le modèle ne détecte pas de risque significatif — Confiance : {confidence:.1%}</div>'
            f'</div></div>',
            unsafe_allow_html=True,
        )


def _gauge(proba_positive: float) -> go.Figure:
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=proba_positive * 100,
        number={"suffix": "%", "font": {"size": 36, "color": COLORS["navy"]}},
        title={"text": "Probabilité de diabète", "font": {"size": 14, "color": COLORS["navy"]}},
        gauge={
            "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#dee2e6"},
            "bar": {"color": COLORS["accent"], "thickness": 0.25},
            "bgcolor": "white",
            "borderwidth": 0,
            "steps": [
                {"range": [0,  35],  "color": "#e8faf4"},
                {"range": [35, 65],  "color": "#fff8ee"},
                {"range": [65, 100], "color": "#fff0f0"},
            ],
            "threshold": {
                "line": {"color": COLORS["muted"], "width": 2},
                "thickness": 0.75,
                "value": 50,
            },
        },
    ))
    apply_chart_style(fig, height=260)
    fig.update_layout(margin=dict(t=60, b=20, l=30, r=30))
    return fig


def _proba_bar(probabilities) -> go.Figure:
    fig = go.Figure(go.Bar(
        x=["Non diabétique", "Diabétique"],
        y=[probabilities[0] * 100, probabilities[1] * 100],
        marker_color=[COLORS["Non diabétique"], COLORS["Diabétique"]],
        text=[f"{probabilities[0]:.1%}", f"{probabilities[1]:.1%}"],
        textposition="outside",
        textfont=dict(size=14, color=COLORS["navy"]),
        width=0.45,
    ))
    apply_chart_style(fig, height=260)
    fig.update_layout(
        title="Répartition des probabilités",
        yaxis=dict(range=[0, 115], title="Probabilité (%)", ticksuffix="%"),
        xaxis_title="",
        showlegend=False,
        margin=dict(t=60, b=20, l=50, r=20),
    )
    return fig


def _comparison_chart(df: pd.DataFrame, user_values: dict[str, float]) -> go.Figure:
    means_all  = df.drop(columns=[TARGET_COL]).mean()
    means_diab = df[df[TARGET_COL] == 1].drop(columns=[TARGET_COL]).mean()

    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Vous",
        x=FEATURE_NAMES,
        y=[user_values[f] for f in FEATURE_NAMES],
        marker_color=COLORS["accent"],
        marker_line=dict(width=0),
    ))
    fig.add_trace(go.Bar(
        name="Moy. globale",
        x=FEATURE_NAMES,
        y=means_all[FEATURE_NAMES].values,
        marker_color=COLORS["muted"],
        marker_line=dict(width=0),
    ))
    fig.add_trace(go.Bar(
        name="Moy. diabétiques",
        x=FEATURE_NAMES,
        y=means_diab[FEATURE_NAMES].values,
        marker_color=COLORS["Diabétique"],
        opacity=0.75,
        marker_line=dict(width=0),
    ))
    apply_chart_style(fig, height=380)
    fig.update_layout(
        barmode="group",
        title="Vos valeurs vs moyennes du dataset",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        bargap=0.25, bargroupgap=0.05,
    )
    return fig


def _build_form(df: pd.DataFrame) -> dict[str, float] | None:
    """Render the input form and return values on submit, else None."""
    stats = df.drop(columns=[TARGET_COL]).describe()

    with st.form("prediction_form"):
        st.subheader("Entrez vos données médicales")
        col1, col2 = st.columns(2)

        inputs: dict[str, float] = {}
        left_features  = FEATURE_NAMES[:4]
        right_features = FEATURE_NAMES[4:]

        for feat, col in zip(left_features + right_features,
                             [col1] * 4 + [col2] * 4):
            lo, hi, step = FEATURE_RANGES[feat]
            default = (
                round(float(stats.loc["mean", feat]), 3)
                if isinstance(step, float)
                else int(stats.loc["mean", feat])
            )
            fmt = f"%.{len(str(step).split('.')[-1])}f" if isinstance(step, float) else "%d"

            with col:
                val = st.number_input(
                    FEATURE_LABELS[feat],
                    min_value=lo, max_value=hi,
                    value=default, step=step, format=fmt,
                )
                inputs[feat] = val

        submitted = st.form_submit_button("🔍  Prédire", use_container_width=True)

    return inputs if submitted else None


def render(df: pd.DataFrame, bundle: ModelBundle) -> None:
    st.title("Prédiction du risque de diabète")
    st.markdown(
        f"Renseignez vos données médicales. Le modèle **Random Forest** "
        f"(précision sur le test set : **{bundle.accuracy:.1%}**) évaluera votre risque."
    )

    # Feature importance expander
    with st.expander("📌  Importance des variables du modèle"):
        fig_imp = go.Figure(go.Bar(
            x=bundle.feature_importances.values,
            y=bundle.feature_importances.index,
            orientation="h",
            marker_color=COLORS["accent"],
            marker_colorscale=None,
            text=[f"{v:.3f}" for v in bundle.feature_importances.values],
            textposition="outside",
        ))
        apply_chart_style(fig_imp, height=290)
        fig_imp.update_layout(
            title="Importance des variables (Random Forest)",
            xaxis_title="Score d'importance",
            margin=dict(t=50, b=20, l=160, r=60),
        )
        st.plotly_chart(fig_imp, use_container_width=True)

    st.markdown("---")

    user_values = _build_form(df)

    if user_values is not None:
        result = predict(bundle, user_values)

        _result_banner(result["prediction"], result["confidence"])
        st.markdown("---")

        col_gauge, col_bar = st.columns(2)
        with col_gauge:
            st.plotly_chart(_gauge(result["proba_positive"]), use_container_width=True)
        with col_bar:
            st.plotly_chart(_proba_bar(result["probabilities"]), use_container_width=True)

        st.plotly_chart(_comparison_chart(df, user_values), use_container_width=True)

        with st.expander("📋  Rapport de classification complet (test set)"):
            st.code(bundle.report, language="text")
