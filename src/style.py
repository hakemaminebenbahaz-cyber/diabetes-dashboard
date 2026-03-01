"""
Visual style: global CSS injection and Plotly chart helpers.
All colours, fonts, and layout defaults live here.
"""

import plotly.graph_objects as go
import streamlit as st

# ── Chart constants ───────────────────────────────────────────────────────────
_TRANSPARENT = "rgba(0,0,0,0)"
_GRID        = "#edf2fb"
_FONT        = "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
_INK         = "#1b263b"

_BASE_LAYOUT = dict(
    paper_bgcolor = _TRANSPARENT,
    plot_bgcolor  = _TRANSPARENT,
    font          = dict(family=_FONT, color=_INK, size=12),
    title_font    = dict(family=_FONT, size=15, color=_INK, weight=600),
    xaxis         = dict(gridcolor=_GRID, linecolor="#dee2e6",
                         zerolinecolor=_GRID, tickfont=dict(size=11)),
    yaxis         = dict(gridcolor=_GRID, linecolor="#dee2e6",
                         zerolinecolor=_GRID, tickfont=dict(size=11)),
    margin        = dict(t=50, b=40, l=50, r=20),
    hoverlabel    = dict(bgcolor="white", font_size=13,
                         font_family=_FONT, bordercolor="#dee2e6"),
    legend        = dict(bgcolor=_TRANSPARENT, borderwidth=0,
                         font=dict(size=12)),
)


def apply_chart_style(fig: go.Figure, height: int = 400) -> go.Figure:
    """Apply the project's visual identity to any Plotly figure."""
    fig.update_layout(height=height, **_BASE_LAYOUT)
    return fig


# ── Global CSS ────────────────────────────────────────────────────────────────
_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ── Base ────────────────────────────────── */
html, body, [class*="css"] {
    font-family: Inter, sans-serif;
}

/* ── Sidebar ─────────────────────────────── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1b2a 0%, #1b263b 100%) !important;
    border-right: 1px solid #243447;
}
[data-testid="stSidebar"] * { color: #cdd6f4 !important; }

[data-testid="stSidebar"] .stRadio > div { gap: 6px; }
[data-testid="stSidebar"] .stRadio label {
    background: rgba(255,255,255,.05);
    border-radius: 8px;
    padding: 10px 14px !important;
    font-size: 0.93rem !important;
    font-weight: 500 !important;
    transition: background .15s;
    cursor: pointer;
    width: 100%;
}
[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(255,255,255,.12) !important;
}
.sidebar-logo {
    font-size: 1.25rem; font-weight: 700;
    color: #ffffff !important;
    letter-spacing: .02em;
    margin-bottom: 4px;
}
.sidebar-stat {
    background: rgba(255,255,255,.07);
    border-radius: 8px;
    padding: 10px 14px;
    margin: 4px 0;
    font-size: 0.83rem;
    display: flex; justify-content: space-between;
}
.sidebar-stat span { color: #93c5fd !important; font-weight: 600; }

/* ── Page title ──────────────────────────── */
h1 {
    font-weight: 700 !important;
    font-size: 1.85rem !important;
    color: #1b263b !important;
    padding-bottom: 10px !important;
    border-bottom: 3px solid #4361ee;
    display: inline-block;
    margin-bottom: 8px !important;
}

/* ── Section headings ────────────────────── */
h2 { font-weight: 600 !important; color: #1b263b !important; font-size: 1.2rem !important; }
h3 { font-weight: 600 !important; color: #344767 !important; font-size: 1rem !important; }

/* ── KPI cards ───────────────────────────── */
.kpi-card {
    border-radius: 14px;
    padding: 22px 24px;
    margin: 4px 0;
    color: white;
    box-shadow: 0 4px 20px rgba(0,0,0,.12);
    position: relative; overflow: hidden;
}
.kpi-card::after {
    content: "";
    position: absolute; bottom: -20px; right: -20px;
    width: 90px; height: 90px;
    border-radius: 50%;
    background: rgba(255,255,255,.10);
}
.kpi-value { font-size: 2.1rem; font-weight: 700; line-height: 1.1; }
.kpi-label {
    font-size: 0.75rem; font-weight: 600;
    margin-top: 6px; opacity: .85;
    text-transform: uppercase; letter-spacing: .07em;
}
.kpi-blue   { background: linear-gradient(135deg, #4361ee 0%, #3a0ca3 100%); }
.kpi-red    { background: linear-gradient(135deg, #ef233c 0%, #9d0208 100%); }
.kpi-green  { background: linear-gradient(135deg, #06d6a0 0%, #028090 100%); }
.kpi-orange { background: linear-gradient(135deg, #f4a261 0%, #e76f51 100%); }

/* ── Section divider ─────────────────────── */
hr { border-color: #e9ecef !important; margin: 1.6rem 0 !important; }

/* ── Tabs ────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    border-bottom: 2px solid #e9ecef !important;
    padding-bottom: 0 !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px 8px 0 0 !important;
    padding: 0 22px !important;
    height: 44px;
    font-weight: 500 !important;
    color: #6c757d !important;
    background: transparent !important;
    border: none !important;
}
.stTabs [aria-selected="true"] {
    background: #eef2ff !important;
    color: #4361ee !important;
    border-bottom: 2px solid #4361ee !important;
}

/* ── Prediction banners ──────────────────── */
.prediction-box {
    border-radius: 12px; padding: 20px 24px;
    margin: 16px 0; display: flex;
    align-items: center; gap: 18px;
    font-family: Inter, sans-serif;
}
.pred-icon { font-size: 2.4rem; flex-shrink: 0; }
.pred-title { font-size: 1.15rem; font-weight: 700; }
.pred-sub   { font-size: 0.88rem; font-weight: 400; margin-top: 3px; opacity: .75; }
.risk    { background: #fff5f5; border-left: 5px solid #ef233c; color: #9d0208; }
.no-risk { background: #f0fdf9; border-left: 5px solid #06d6a0; color: #065f46; }

/* ── Form inputs ─────────────────────────── */
[data-testid="stNumberInput"] input {
    border-radius: 8px !important;
    border-color: #dee2e6 !important;
    font-size: 0.95rem !important;
}
[data-testid="stNumberInput"] input:focus {
    border-color: #4361ee !important;
    box-shadow: 0 0 0 3px rgba(67,97,238,.15) !important;
}

/* ── Submit button ───────────────────────── */
[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #4361ee, #3a0ca3) !important;
    color: white !important; border: none !important;
    border-radius: 10px !important;
    font-size: 1rem !important; font-weight: 600 !important;
    padding: 12px 0 !important;
    box-shadow: 0 4px 15px rgba(67,97,238,.40) !important;
    transition: opacity .2s, transform .15s !important;
}
[data-testid="stFormSubmitButton"] > button:hover {
    opacity: .9 !important;
    transform: translateY(-1px) !important;
}

/* ── Expander ────────────────────────────── */
[data-testid="stExpander"] {
    border: 1px solid #e9ecef !important;
    border-radius: 10px !important;
}
[data-testid="stExpanderToggleIcon"] { color: #4361ee !important; }

/* ── Dataframe ───────────────────────────── */
[data-testid="stDataFrame"] { border-radius: 10px; overflow: hidden; }
</style>
"""


def inject_css() -> None:
    """Inject the global stylesheet into the running Streamlit app."""
    st.markdown(_CSS, unsafe_allow_html=True)
