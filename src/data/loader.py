"""
Data loading and basic preprocessing.
"""

import pandas as pd
import streamlit as st

from src.config import DATA_PATH, OUTCOME_LABELS, TARGET_COL


@st.cache_data
def load_data() -> pd.DataFrame:
    """Load the diabetes CSV and return a clean DataFrame."""
    df = pd.read_csv(DATA_PATH)
    return df


def get_labeled(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of df with Outcome replaced by readable labels."""
    out = df.copy()
    out[TARGET_COL] = out[TARGET_COL].map(OUTCOME_LABELS)
    return out


def get_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Descriptive statistics for all features (no Outcome column)."""
    stats = (
        df.drop(columns=[TARGET_COL])
        .describe()
        .T[["mean", "std", "min", "max"]]
        .round(2)
    )
    stats.columns = ["Moyenne", "Écart-type", "Min", "Max"]
    return stats


def get_class_counts(df: pd.DataFrame) -> dict[str, int]:
    """Return {label: count} for each Outcome class."""
    return (
        df[TARGET_COL]
        .map(OUTCOME_LABELS)
        .value_counts()
        .to_dict()
    )
