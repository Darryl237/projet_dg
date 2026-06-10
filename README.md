# GDM Risk Prediction — First-Trimester Clinical Model

A machine learning project for predicting **gestational diabetes mellitus (GDM)** risk
at the first trimester of pregnancy, using only clinical and sociodemographic variables
available before any biological testing.

> **Research prototype only.** This tool is not validated as a medical device and must
> not be used for autonomous clinical decision-making without appropriate medical,
> ethical, institutional, and regulatory validation.

---

## Table of Contents

- [Clinical Context](#clinical-context)
- [Models](#models)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Making a Prediction](#making-a-prediction)
- [Data](#data)
- [Authors and Academic Context](#authors-and-academic-context)
- [Contributing](#contributing)

---

## Clinical Context

**Gestational diabetes mellitus (GDM)** affects approximately 10–15% of pregnancies
and is associated with serious maternal and neonatal complications. Current screening
relies on biological tests (fasting glucose, OGTT) performed at 24–28 weeks —
too late for early preventive intervention.

**Objective:** Build a risk stratification model that flags high-risk patients at the
**first trimester** using only clinical variables (age, BMI, blood pressure, obstetric
history, lifestyle), with no biological variables as model inputs.

**Training population:** Simulated French cohort of 30,000 pregnancies
(`dataset_dg_france_30000_final`), reflecting the clinical diversity of a national
screening program. External validation was performed on two independent cohorts
(243 confirmed positive cases, 212 confirmed negative cases).

**Clinical design choice:** The decision threshold is set at **0.06** (very low),
prioritising high sensitivity (88.7%) and high NPV (96.6%) to minimise missed cases
in a population-level screening context.

---

## Models

Four models were trained, calibrated (Isotonic Regression), and evaluated:

| Model | AUC-ROC | AUC-PR | Brier Score | External Detection |

|---|---|---|---|---|
| **Logistic Regression** ✅ | **0.759** | **0.334** | **0.088** | 92.6% (18 FN / 243) |
| XGBoost | 0.753 | 0.320 | 0.089 | 81% (38 FN / 243) |
| Random Forest | 0.748 | 0.298 | 0.090 | 93% (14 FN / 243) |
| SVM | 0.760 | 0.335 | 0.088 | 94.7% (13 FN / 243) |

**Selected model:** Logistic Regression with Isotonic Calibration
(`dg_lr_isotonic_bundle.joblib`) — best AUC-ROC, AUC-PR, and Brier Score;
most interpretable for clinical deployment.

All four model bundles are preserved in `artifacts/models/` for comparison.
The Random Forest bundle (91 MB) must be distributed via Git LFS or external storage —
do not push it to standard Git.

---

## Project Structure

```.
├── app/
│   ├── predictor.py          # Inference class — load bundle and predict
│   ├── preprocessing.py      # Input harmonisation utilities
│   ├── api/                  # Future FastAPI backend (scaffolded)
│   └── web/                  # Future web frontend (scaffolded)
│
├── artifacts/
│   ├── models/
│   │   ├── dg_lr_isotonic_bundle.joblib    # Selected model (LR)
│   │   ├── xgb_isotonic_bundle.joblib
│   │   ├── svm_isotonic_bundle.joblib
│   │   ├── rf_isotonic_bundle.joblib       # 91 MB — use LFS
│   │   └── metadata_model.json             # Full model card
│   ├── feature_schema/
│   │   └── input_schema.json               # 18 expected features + types
│   ├── threshold.json                      # Decision threshold: 0.06
│   ├── metrics_final.json                  # Internal test set metrics
│   └── confusion_matrix_0_06.png           # Confusion matrix at threshold 0.06
│
├── data/                     # Not versioned — see Data section below
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── docs/                     # Reserved for future documentation
│
├── notebooks/                # Numbered, reproducible data science workflow
│   ├── 00_cadrage_scientifique_et_objectifs.ipynb
│   ├── 01_chargement_audit_qualite.ipynb
│   ├── 02_eda_medicale_complete.ipynb
│   ├── 03_nettoyage_preprocessing.ipynb
│   ├── 04_variable_selection_officielle.ipynb
│   ├── 05_modelisation_baseline.ipynb      # LR — exports threshold + metrics
│   ├── 06_validation_externe_david.ipynb
│   ├── 07_modelisation_xgboost.ipynb
│   ├── 08_modelisation_random_forest.ipynb
│   ├── 09_modelisation_svm.ipynb
│   ├── 10_validation_externe_243_positifs.ipynb
│   └── 11_stats_descriptives_cas_positifs_243.ipynb
│
├── reports/
│   └── benchmark_modeles_dg.csv            # Final model comparison table
│
├── .env.example              # Environment variable template
├── requirements.txt
└── README.md
```

---

## Installation

**Requirements:** Python 3.11.x, Git.

```bash
git clone <repository-url>
cd Projet_dg
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m ipykernel install --user --name projet-dg --display-name "Python (projet-dg)"
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name projet-dg --display-name "Python (projet-dg)"
```

**Copy the environment template:**

```bash
cp .env.example .env   # macOS/Linux
# or
Copy-Item .env.example .env   # Windows PowerShell
```

The `.env` file is ignored by Git. Never commit secrets, personal paths, or API keys.

---

## Making a Prediction

The selected model is distributed as a self-contained `.joblib` bundle that includes
the full preprocessing pipeline (imputer + encoder + scaler) and the calibrated model.
**No separate preprocessing step is needed at inference.**

### 1. Load the bundle

```python
import joblib
import pandas as pd

bundle = joblib.load("artifacts/models/dg_lr_isotonic_bundle.joblib")
```

### 2. Prepare input data

Input must be a `DataFrame` with exactly the 18 features listed in
`artifacts/feature_schema/input_schema.json`, in any column order:

```python
patient = pd.DataFrame([{
    "age_maternel": 32,
    "parite": "Primipare",
    "niveau_etude": "Superieur",
    "zone_residence": "Urbain",
    "imc": 27.4,
    "ta_systolique": 118.0,
    "ta_diastolique": 76.0,
    "hta_chronique": "Non",
    "sedentarite": "Non",
    "tabagisme": "Non",
    "alcoolisme": "Non",
    "atcd_gdm": "Non",
    "atcd_macrosomie": "Non",
    "atcd_preeclampsie": "Non",
    "atcd_familial_diabete_1er_deg": "Oui",
    "sopk": "Non",
    "grossesse_multiple": "Non",
    "sa_premiere_consult": 10,
}])
```

Missing categorical values should be filled with `"Non_renseigne"` before passing
to the bundle. Missing numeric values will be imputed by the embedded pipeline.

### 3. Predict

```python
import json

with open("artifacts/threshold.json") as f:
    threshold = json.load(f)["threshold"]   # 0.06

proba = bundle.predict_proba(patient)[:, 1][0]
label = "GDM risk — refer for OGTT" if proba >= threshold else "Low risk"

print(f"Probability: {proba:.3f} | Decision: {label}")
```

### 4. Check the model card

All model metadata (features, metrics, threshold justification, inference notes)
are documented in `artifacts/models/metadata_model.json`.

---

## Data

**Raw and processed data are not included in this repository.**

Patient-level data may contain sensitive personal information. Excluding them from
version control follows GDPR principles and standard medical research ethics.

**To reproduce the notebooks locally**, place the following files in the expected paths:

```data/raw/
├── dataset_dg_france_30000_final.csv
├── cas_positifs_243.csv
├── cas_negatifs_212.csv
└── cas_positifs_projet_dg.csv

data/processed/
├── dataset_dg_france_30000_clean.csv
├── david_external_harmonized.csv
├── cas_positifs_243_harmonises_modele.csv
└── validation_externe_complete_455_harmonisee.csv
```

Contact the project owner for access to the training data or the data generation
protocol.

**Note on the external validation cohort:** The positive (243 cases) and negative
(212 cases) validation cohorts were collected via a standardised clinical form in
Cameroon. The raw collection files contain direct and indirect identifiers
(submission timestamps, profession, exact locality) and must be fully anonymised
before any sharing. These files are excluded from version control and are **not
included in this repository** for privacy and ethical reasons.

**Note on the external validation cohort:** The 243-case positive cohort and the
212-case negative cohort were collected via a standardised clinical form. The raw
collection files contain direct and indirect identifiers (timestamps, profession,
exact location) and must be anonymised before any sharing.

---

## Authors and Academic Context

Darryl MOMO & David Ben ZAZA, 2026

This project was developed as part of a [degree/research program] at [institution].

For questions about the clinical design, variable selection, or ethical framework,
contact: [contact information]

---

## Contributing

Before opening a pull request:

1. Do not commit `.env`, `.venv/`, patient data, or `.joblib` model files.
2. Verify that notebooks run in numbered order with the local data files.
3. Document any change to the feature schema in both `input_schema.json` and
   `metadata_model.json`.
4. Update this README if the installation or inference workflow changes.
5. Share large model artifacts via the agreed channel (Git LFS, DVC, or shared
   storage) — not via standard Git.
