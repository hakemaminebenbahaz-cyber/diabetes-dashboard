"""
Global configuration: constants, color palette, and feature metadata.
"""

# ── Dataset columns ───────────────────────────────────────────────────────────
FEATURE_NAMES = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
]

TARGET_COL = "Outcome"

FEATURE_LABELS: dict[str, str] = {
    "Pregnancies":              "Nombre de grossesses",
    "Glucose":                  "Glycémie (mg/dL)",
    "BloodPressure":            "Pression artérielle diastolique (mmHg)",
    "SkinThickness":            "Épaisseur pli cutané triceps (mm)",
    "Insulin":                  "Insuline sérique 2h (µU/mL)",
    "BMI":                      "IMC — Indice de masse corporelle",
    "DiabetesPedigreeFunction": "Fonction pedigree diabétique",
    "Age":                      "Âge (années)",
}

FEATURE_RANGES: dict[str, tuple] = {
    "Pregnancies":              (0,   20,  1),
    "Glucose":                  (0,   300, 1),
    "BloodPressure":            (0,   140, 1),
    "SkinThickness":            (0,   100, 1),
    "Insulin":                  (0,   900, 1),
    "BMI":                      (0.0, 70.0, 0.1),
    "DiabetesPedigreeFunction": (0.0, 3.0,  0.001),
    "Age":                      (1,   120, 1),
}

# ── Outcome labels ────────────────────────────────────────────────────────────
OUTCOME_LABELS: dict[int, str] = {
    0: "Non diabétique",
    1: "Diabétique",
}

# ── Color palette ─────────────────────────────────────────────────────────────
COLORS: dict[str, str] = {
    "Diabétique":     "#EF233C",   # medical red
    "Non diabétique": "#06D6A0",   # teal green
    "accent":         "#4361EE",   # royal blue
    "muted":          "#8D99AE",   # cool gray
    "orange":         "#F4A261",   # warm orange
    "navy":           "#1B263B",   # dark navy (sidebar)
}

# ── Model ─────────────────────────────────────────────────────────────────────
RF_N_ESTIMATORS = 200
RF_RANDOM_STATE  = 42
TEST_SIZE        = 0.2

# ── App ───────────────────────────────────────────────────────────────────────
DATA_PATH = "data/diabetes.csv"

PAGES = {
    "Vue générale":       "📊 Vue générale",
    "Analyse des données": "🔬 Analyse des données",
    "Prédiction":         "🤖 Prédiction",
}
