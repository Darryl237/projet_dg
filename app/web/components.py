"""Reusable UI components for the Projet DG Streamlit interface.

Key design principle: multi-card rows are rendered as a single HTML block
using the .dg-card-grid / .dg-metric-grid CSS grid system defined in
theme.py — this is the only reliable way to get equal-height siblings in
Streamlit, since st.columns() renders each column as an independent div.
"""

from __future__ import annotations

from typing import Any

import streamlit as st

from app.web.translations import t


# ── Page header ────────────────────────────────────────────────────────────────

def render_page_header(title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="page-intro"><h2>{title}</h2><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )


# ── Disclaimer banners ─────────────────────────────────────────────────────────

def render_medical_disclaimer(lang: str) -> None:
    st.markdown(
        f'<div class="medical-disclaimer">{t("disclaimer_text", lang)}</div>',
        unsafe_allow_html=True,
    )


def render_compliance_box(lang: str) -> None:
    st.markdown(
        f'<div class="disclaimer-box">{t("team_compliance", lang)}</div>',
        unsafe_allow_html=True,
    )


# ── Feature / dashboard cards ──────────────────────────────────────────────────

def render_feature_cards(cards: list[tuple[str, str, str, str]]) -> None:
    """Render a row of equal-height feature cards as a single HTML grid block.

    Each card is a tuple: (number_str, title, description, badge_label).
    Renders inside a CSS grid so all cards share the same height regardless
    of text length — essential for projection quality.
    """
    n = len(cards)
    col_class = {2: "cols-2", 3: "cols-3", 4: "cols-4"}.get(n, "cols-4")

    inner = ""
    for number, title, description, badge in cards:
        inner += f"""
        <div class="dg-card">
            <span class="dg-card-number">{number}</span>
            <h3>{title}</h3>
            <p>{description}</p>
            <span class="dg-badge">{badge}</span>
        </div>"""

    st.markdown(
        f'<div class="dg-card-grid {col_class}">{inner}</div>',
        unsafe_allow_html=True,
    )


# ── Info cards (model page, 2-up) ─────────────────────────────────────────────

def render_info_cards(cards: list[tuple[str, str, str, str]]) -> None:
    """Render 2 equal-height info cards (eyebrow, title, body, footer).

    Each card: (eyebrow, title, body, footer).
    """
    inner = ""
    for eyebrow, title, body, footer in cards:
        inner += f"""
        <div class="dg-info-card">
            <div class="dg-info-eyebrow">{eyebrow}</div>
            <div class="dg-info-title">{title}</div>
            <div class="dg-info-body">{body}</div>
            {"" if not footer else f'<div class="dg-info-footer">{footer}</div>'}
        </div>"""

    st.markdown(
        f'<div class="dg-card-grid cols-2">{inner}</div>',
        unsafe_allow_html=True,
    )


# ── Metric tiles ───────────────────────────────────────────────────────────────

def render_metric_row(tiles: list[tuple[str, str, str]], cols: int = 4) -> None:
    """Render a row of equal-height metric tiles as a single HTML grid block.

    Each tile: (value, label, hint).  All tiles in the row share height.
    """
    inner = ""
    for value, label, hint in tiles:
        hint_html = f'<div class="m-hint">{hint}</div>' if hint else ""
        inner += f"""
        <div class="dg-metric">
            <div class="m-value">{value}</div>
            <div class="m-label">{label}</div>
            {hint_html}
        </div>"""

    col_cls = f"cols-{cols}" if cols in (2, 3, 4) else ""
    st.markdown(
        f'<div class="dg-metric-grid {col_cls}">{inner}</div>',
        unsafe_allow_html=True,
    )


def render_dashboard_metrics(lang: str, metadata: dict[str, Any], threshold: float) -> None:
    """Render the home-page KPI row using live data from metadata_model.json."""
    n_candidates = len(metadata.get("candidate_models", []))
    n_features   = metadata.get("data", {}).get("n_features", 18)
    n_rows       = metadata.get("data", {}).get("n_rows", 30000)
    n_rows_str   = f"{n_rows:,}".replace(",", " ")  # narrow non-breaking space

    if lang == "fr":
        tiles = [
            (str(n_features),        "Variables",     "Entrées cliniques"),
            (f"{threshold:.0%}",     "Seuil",         "Seuil de décision"),
            (str(n_candidates),      "Modèles",       "Candidats comparés"),
            (n_rows_str,             "Observations",  "Données d'entraînement"),
        ]
    else:
        tiles = [
            (str(n_features),        "Features",      "Clinical inputs"),
            (f"{threshold:.0%}",     "Threshold",     "Decision threshold"),
            (str(n_candidates),      "Models",        "Candidates compared"),
            (n_rows_str,             "Records",       "Training data"),
        ]

    render_metric_row(tiles, cols=4)


# ── Result card ────────────────────────────────────────────────────────────────

def render_result_card(lang: str, result: dict[str, Any], threshold: float) -> None:
    probability = float(result.get("risk_probability", 0.0))
    is_high     = bool(result.get("predicted_positive", probability >= threshold))
    model_name  = result.get("model_name", "Logistic Regression")

    risk_label  = t("result_high_risk",  lang) if is_high else t("result_low_risk",  lang)
    interp      = t("result_high_interp", lang) if is_high else t("result_low_interp", lang)
    risk_css    = "risk-high" if is_high else ""
    value_css   = "high"      if is_high else "low"

    prob_pct    = f"{probability:.1%}"
    thr_pct     = f"{threshold:.0%}"

    model_lbl   = t("result_model_used", lang)
    thr_lbl     = t("result_threshold",  lang)
    not_diag    = t("result_not_diagnosis", lang)
    prob_lbl    = t("result_probability", lang)

    st.markdown(
        f"""
        <div class="result-card {risk_css}">
            <div class="result-prob-col">
                <div class="result-kicker">{prob_lbl}</div>
                <div class="result-value {value_css}">{prob_pct}</div>
            </div>
            <div class="result-info-col">
                <h3>{risk_label}</h3>
                <p>{interp}</p>
                <div class="result-meta">
                    <span>{model_lbl} : {model_name}</span>
                    <span>{thr_lbl} : {thr_pct}</span>
                </div>
                <div class="result-meta" style="margin-top:0.4rem;">
                    <em>{not_diag}</em>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(min(max(probability, 0.0), 1.0))


# ── Login card ─────────────────────────────────────────────────────────────────

def render_login(lang: str) -> bool:
    """Render the centred login card. Returns True on successful auth."""
    with st.container(border=False, key="login_card"):
        brand_col, form_col = st.columns([1, 1.1], gap="large")

        with brand_col:
            st.markdown(
                '<div class="login-logo-text">Projet DG</div>'
                '<div class="login-logo-sub">GDM Risk Prediction</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="login-title">{t("login_system_title", lang)}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="login-subtitle">{t("login_platform_subtitle", lang)}</div>',
                unsafe_allow_html=True,
            )

        with form_col:
            username = st.text_input(
                t("login_username", lang), placeholder="admin", key="login_user"
            )
            password = st.text_input(
                t("login_password", lang),
                type="password",
                placeholder="••••••••",
                key="login_pass",
            )
            if st.button(t("login_button", lang), use_container_width=True):
                if username == "admin" and password == "daikii123":
                    return True
                st.error(t("login_failed", lang))

        st.markdown(
            f'<div class="login-disclaimer">{t("login_disclaimer", lang)}</div>',
            unsafe_allow_html=True,
        )
    return False
