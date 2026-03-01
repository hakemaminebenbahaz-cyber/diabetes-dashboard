# Diabetes Dashboard

Une application web interactive pour **analyser des données médicales et prédire le risque de diabète**, développée avec Python et Streamlit dans le cadre d'un projet personnel de data science.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.54-red?logo=streamlit)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-1.8-orange?logo=scikit-learn)
![Plotly](https://img.shields.io/badge/Plotly-6.5-blueviolet?logo=plotly)

---

## Fonctionnalités

### Page 1 — Vue générale
- Cartes KPI : nombre total de patients, diabétiques, non diabétiques, taux de prévalence
- Graphique en donut interactif sur la répartition des classes
- Tableau de statistiques descriptives (moyenne, écart-type, min, max)
- Aperçu du dataset

### Page 2 — Analyse des données
- **Distributions** : histogrammes par variable, segmentés par statut diabétique
- **Corrélations** : heatmap interactive + graphique des corrélations avec l'outcome
- **Boxplots** : comparaison des variables selon le statut diabétique

### Page 3 — Prédiction
- Formulaire de saisie des données médicales (8 variables cliniques)
- Prédiction par Random Forest avec score de confiance
- Jauge de probabilité et graphique comparatif
- Comparaison des valeurs du patient avec les moyennes du dataset
- Rapport de classification complet (précision, rappel, F1)

---

## Dataset

**Pima Indians Diabetes Dataset** — [UCI Machine Learning Repository](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database)

| Variable | Description |
|---|---|
| Pregnancies | Nombre de grossesses |
| Glucose | Concentration en glucose (mg/dL) |
| BloodPressure | Pression artérielle diastolique (mmHg) |
| SkinThickness | Épaisseur du pli cutané (mm) |
| Insulin | Insuline sérique 2h (µU/mL) |
| BMI | Indice de masse corporelle |
| DiabetesPedigreeFunction | Score génétique de diabète |
| Age | Âge (années) |
| Outcome | 1 = diabétique, 0 = non diabétique |

768 patients · 8 variables · Classification binaire

---

## Modèle

| | |
|---|---|
| Algorithme | Random Forest Classifier |
| Nombre d'arbres | 200 estimateurs |
| Split train / test | 80% / 20% (stratifié) |
| Prétraitement | StandardScaler |
| Accuracy (test) | ~75% |

---

## Structure du projet

```
diabetes-dashboard/
├── app.py                  # Point d'entrée — routing & sidebar
├── src/
│   ├── config.py           # Constantes : features, couleurs, plages
│   ├── data/
│   │   └── loader.py       # Chargement et prétraitement des données
│   ├── models/
│   │   └── trainer.py      # Entraînement, évaluation, inférence
│   └── views/
│       ├── overview.py     # Page 1 — Vue générale
│       ├── analysis.py     # Page 2 — Analyse des données
│       └── prediction.py   # Page 3 — Prédiction
├── data/
│   └── diabetes.csv
├── requirements.txt
└── .gitignore
```

---

## Lancer le projet

### 1. Cloner le dépôt

```bash
git clone https://github.com/hakemaminebenbahaz-cyber/diabetes-dashboard.git
cd diabetes-dashboard
```

### 2. Créer un environnement virtuel

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Lancer l'application

```bash
streamlit run app.py
```

L'application s'ouvre automatiquement sur `http://localhost:8501`.

---

## Stack technique

- **[Streamlit](https://streamlit.io/)** — interface web
- **[Pandas](https://pandas.pydata.org/)** — manipulation des données
- **[Plotly](https://plotly.com/python/)** — graphiques interactifs
- **[Scikit-learn](https://scikit-learn.org/)** — machine learning
- **[NumPy](https://numpy.org/)** — calcul numérique

---

## Auteur

**Benbahaz Hakem Amine** — Étudiant en Bachelor IA & Data Science à l'EPSI Paris.

[GitHub](https://github.com/hakemaminebenbahaz-cyber)