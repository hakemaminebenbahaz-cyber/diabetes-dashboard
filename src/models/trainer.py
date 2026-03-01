"""
Random Forest model: training, evaluation, and inference.
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from src.config import (
    FEATURE_NAMES,
    RF_N_ESTIMATORS,
    RF_RANDOM_STATE,
    TARGET_COL,
    TEST_SIZE,
)


@dataclass
class ModelBundle:
    """Groups the trained classifier, scaler, and evaluation metrics."""

    clf: RandomForestClassifier
    scaler: StandardScaler
    accuracy: float
    report: str
    feature_importances: pd.Series


@st.cache_resource
def train_model(df: pd.DataFrame) -> ModelBundle:
    """
    Train a Random Forest classifier on the diabetes dataset.

    Returns a ModelBundle with the fitted model, scaler, and metrics.
    """
    X = df[FEATURE_NAMES]
    y = df[TARGET_COL]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=TEST_SIZE,
        random_state=RF_RANDOM_STATE,
        stratify=y,
    )

    scaler = StandardScaler()
    X_train_sc = scaler.fit_transform(X_train)
    X_test_sc  = scaler.transform(X_test)

    clf = RandomForestClassifier(
        n_estimators=RF_N_ESTIMATORS,
        random_state=RF_RANDOM_STATE,
        n_jobs=-1,
    )
    clf.fit(X_train_sc, y_train)

    y_pred   = clf.predict(X_test_sc)
    accuracy = accuracy_score(y_test, y_pred)
    report   = classification_report(y_test, y_pred, target_names=["Non diabétique", "Diabétique"])

    importances = pd.Series(clf.feature_importances_, index=FEATURE_NAMES).sort_values(ascending=True)

    return ModelBundle(
        clf=clf,
        scaler=scaler,
        accuracy=accuracy,
        report=report,
        feature_importances=importances,
    )


def predict(bundle: ModelBundle, input_values: dict[str, float]) -> dict:
    """
    Run inference for a single patient.

    Parameters
    ----------
    bundle : ModelBundle
        Trained model bundle.
    input_values : dict
        Feature name → value mapping.

    Returns
    -------
    dict with keys: prediction (int), confidence (float), probabilities (array)
    """
    X = pd.DataFrame([input_values], columns=FEATURE_NAMES)
    X_sc = bundle.scaler.transform(X)

    prediction   = int(bundle.clf.predict(X_sc)[0])
    probabilities = bundle.clf.predict_proba(X_sc)[0]
    confidence   = float(probabilities[prediction])

    return {
        "prediction":    prediction,
        "confidence":    confidence,
        "probabilities": probabilities,
        "proba_positive": float(probabilities[1]),
    }
