"""Projet DG — Streamlit entry point.

Run with:
    streamlit run app/web/streamlit_app.py

Architecture:
    streamlit_app.py  — config, auth gate, language selector, sidebar nav, routing
    theme.py          — CSS injection
    components.py     — reusable UI widgets
    pages.py          — full page renderers
    translations.py   — bilingual string dictionary
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import streamlit as st

# ── Ensure project root is on sys.path ─────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ── Artifact paths ─────────────────────────────────────────────────────────────
SCHEMA_PATH          = PROJECT_ROOT / "artifacts" / "feature_schema" / "input_schema.json"
THRESHOLD_PATH       = PROJECT_ROOT / "artifacts" / "threshold.json"
METRICS_PATH         = PROJECT_ROOT / "artifacts" / "metrics_final.json"
METADATA_PATH        = PROJECT_ROOT / "artifacts" / "models" / "metadata_model.json"
CONFUSION_MATRIX_PATH = PROJECT_ROOT / "artifacts" / "confusion_matrix_0_06.png"

# ── Page config (must be the very first Streamlit call) ────────────────────────
st.set_page_config(
    page_title="Projet DG | Démonstration",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Local UI imports (after sys.path is set) ───────────────────────────────────
from app.web.theme import inject_medical_styles          # noqa: E402
from app.web.translations import t                       # noqa: E402
from app.web.components import render_login              # noqa: E402
from app.web.pages import (                              # noqa: E402
    page_home,
    page_prediction,
    page_model_info,
    page_demo_guide,
    page_team,
)
from app.predictor import DGPredictor                    # noqa: E402


# ── CSS ────────────────────────────────────────────────────────────────────────
inject_medical_styles()


# ── Cached loaders ─────────────────────────────────────────────────────────────

@st.cache_data
def _load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


@st.cache_resource
def _load_predictor() -> DGPredictor:
    return DGPredictor(
        model_dir=PROJECT_ROOT / "artifacts" / "models",
        schema_path=SCHEMA_PATH,
        default_model="logistic_regression",
    )


def _get_threshold() -> float:
    data = _load_json(THRESHOLD_PATH)
    return float(data.get("threshold", 0.06))


# ── Language selector (always visible, even on login page) ────────────────────
_lang_raw = st.sidebar.selectbox(
    t("lang_selector", "fr"),
    ["Français", "English"],
    key="lang_selector",
)
LANG: str = "fr" if _lang_raw == "Français" else "en"


# ── Authentication gate ────────────────────────────────────────────────────────
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if not st.session_state["authenticated"]:
    authenticated = render_login(LANG)
    if authenticated:
        st.session_state["authenticated"] = True
        st.rerun()
    st.stop()


# ── Sidebar navigation ─────────────────────────────────────────────────────────
st.sidebar.markdown("---")
st.sidebar.markdown(
    f"<div style='font-weight:700;font-size:1.05rem;color:#0F172A;'>"
    f"{t('app_title', LANG)}</div>"
    f"<div style='font-size:0.82rem;color:#64748B;margin-bottom:0.5rem;'>"
    f"{t('app_subtitle', LANG)}</div>",
    unsafe_allow_html=True,
)

NAV_KEYS = ["nav_home", "nav_prediction", "nav_model_info", "nav_demo_guide", "nav_team"]
nav_labels = [t(k, LANG) for k in NAV_KEYS]

page = st.sidebar.radio(
    "Navigation",
    nav_labels,
    label_visibility="collapsed",
    key="nav_radio",
)

# Logout button at the bottom of the sidebar
st.sidebar.markdown("---")
if st.sidebar.button("🔒 " + ("Déconnexion" if LANG == "fr" else "Log out")):
    st.session_state["authenticated"] = False
    st.rerun()


# ── Load shared data ───────────────────────────────────────────────────────────
metrics  = _load_json(METRICS_PATH)
metadata = _load_json(METADATA_PATH)
threshold = _get_threshold()


# ── Page routing ───────────────────────────────────────────────────────────────
if page == nav_labels[0]:          # Home
    page_home(LANG, metadata, threshold)

elif page == nav_labels[1]:        # Prediction
    try:
        predictor = _load_predictor()
    except Exception as exc:
        st.error(f"Impossible de charger le modèle : {exc}" if LANG == "fr"
                 else f"Unable to load model: {exc}")
        st.stop()
    page_prediction(LANG, predictor, threshold)

elif page == nav_labels[2]:        # Model info
    page_model_info(LANG, metrics, metadata, CONFUSION_MATRIX_PATH)

elif page == nav_labels[3]:        # Demo guide
    page_demo_guide(LANG)

else:                              # Team
    page_team(LANG)
