"""
Diabetes Dashboard — entry point.

Run with:
    streamlit run app.py
"""

import streamlit as st

from src.data.loader import load_data
from src.models.trainer import train_model
from src.style import inject_css
from src.views import analysis, overview, prediction

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Diabetes Dashboard",
    page_icon="assets/favicon.png" if False else "🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()

# ── Data & model (cached) ─────────────────────────────────────────────────────
df     = load_data()
bundle = train_model(df)

# ── Sidebar navigation ────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="sidebar-logo">🩺 Diabetes Dashboard</p>', unsafe_allow_html=True)
    st.caption("Analyse & Prédiction — ML Dashboard")
    st.markdown("---")

    page = st.radio(
        "Navigation",
        options=["Vue generale", "Analyse des donnees", "Prediction"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown(
        f'<div class="sidebar-stat">Patients <span>{len(df)}</span></div>'
        f'<div class="sidebar-stat">Modèle <span>Random Forest</span></div>'
        f'<div class="sidebar-stat">Précision <span>{bundle.accuracy:.1%}</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown("---")
    st.caption("Source : Pima Indians Diabetes Dataset (UCI)")

# ── Page routing ──────────────────────────────────────────────────────────────
if page == "Vue generale":
    overview.render(df)
elif page == "Analyse des donnees":
    analysis.render(df)
elif page == "Prediction":
    prediction.render(df, bundle)
