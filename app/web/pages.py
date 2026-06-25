"""Page renderers for the Projet DG Streamlit UI.

Each function renders one full page.  No prediction logic lives here —
all ML calls go through app.predictor.DGPredictor passed in from
streamlit_app.py.

Layout principle: multi-card rows are rendered as single HTML blocks
(dg-card-grid, dg-metric-grid, dg-step-grid …) so siblings always share
the same height — critical for projection quality.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

from app.predictor import PredictionError          # noqa: F401 (imported for except)
from app.preprocessing import InputValidationError  # noqa: F401
from app.web.components import (
    render_compliance_box,
    render_dashboard_metrics,
    render_feature_cards,
    render_info_cards,
    render_medical_disclaimer,
    render_metric_row,
    render_page_header,
    render_result_card,
)
from app.web.translations import t

# ── Backend-compatible categorical values ──────────────────────────────────────
# Display labels may vary by language, but the value sent to DGPredictor
# is always the French / model-compatible string.

PARITE_DISPLAY = {
    "fr": ["Nullipare", "Primipare", "Multipare"],
    "en": ["Nulliparous (Nullipare)", "Primiparous (Primipare)", "Multiparous (Multipare)"],
}
PARITE_VALUES = ["Nullipare", "Primipare", "Multipare"]

NIVEAU_DISPLAY = {
    "fr": ["Aucun", "Primaire", "Secondaire", "Superieur"],
    "en": ["None (Aucun)", "Primary (Primaire)", "Secondary (Secondaire)", "Higher (Superieur)"],
}
NIVEAU_VALUES = ["Aucun", "Primaire", "Secondaire", "Superieur"]

ZONE_DISPLAY = {
    "fr": ["Urbain", "Rural"],
    "en": ["Urban (Urbain)", "Rural"],
}
ZONE_VALUES = ["Urbain", "Rural"]

OUI_NON_DISPLAY = {
    "fr": ["Non", "Oui"],
    "en": ["No (Non)", "Yes (Oui)"],
}
OUI_NON_VALUES = ["Non", "Oui"]


def _sel(label: str, display: list[str], values: list[str], key: str, index: int = 0) -> str:
    """Selectbox that shows *display* labels but returns the backend *value*."""
    chosen = st.selectbox(label, display, index=index, key=key)
    return values[display.index(chosen)]


# ── Section header helper ──────────────────────────────────────────────────────

def _section(num: str, title: str) -> None:
    st.markdown(
        f'<div class="form-section-header">'
        f'<span class="form-section-num">{num}</span>{title}'
        f'</div>',
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════════════════════════════════════
# HOME
# ══════════════════════════════════════════════════════════════════════════════

def page_home(lang: str, metadata: dict[str, Any], threshold: float) -> None:
    render_page_header(t("home_title", lang), t("home_subtitle", lang))
    render_medical_disclaimer(lang)

    # ── 4 feature cards ───────────────────────────────────────────────────────
    cards = [
        ("01", t("home_card1_title", lang), t("home_card1_body", lang), t("home_card1_badge", lang)),
        ("02", t("home_card2_title", lang), t("home_card2_body", lang), t("home_card2_badge", lang)),
        ("03", t("home_card3_title", lang), t("home_card3_body", lang), t("home_card3_badge", lang)),
        ("04", t("home_card4_title", lang), t("home_card4_body", lang), t("home_card4_badge", lang)),
    ]
    render_feature_cards(cards)

    # ── How-to box ────────────────────────────────────────────────────────────
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(f"**{t('home_how_title', lang)}**")
        st.markdown(t("home_steps", lang))

    # ── KPI tiles ─────────────────────────────────────────────────────────────
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    render_dashboard_metrics(lang, metadata, threshold)


# ══════════════════════════════════════════════════════════════════════════════
# PREDICTION
# ══════════════════════════════════════════════════════════════════════════════

def page_prediction(lang: str, predictor: Any, threshold: float) -> None:
    render_page_header(t("prediction_title", lang), t("prediction_subtitle", lang))
    render_medical_disclaimer(lang)

    with st.form("prediction_form"):

        # ── Step 1: Patient profile ───────────────────────────────────────────
        _section("1", t("step1_title", lang))
        c1, c2, c3 = st.columns(3)
        with c1:
            age_maternel = st.number_input(
                t("lbl_age_maternel", lang),
                min_value=12.0, max_value=55.0, value=30.0, step=1.0, key="age",
            )
        with c2:
            parite_val = _sel(
                t("lbl_parite", lang), PARITE_DISPLAY[lang], PARITE_VALUES, key="parite",
            )
        with c3:
            niveau_val = _sel(
                t("lbl_niveau_etude", lang), NIVEAU_DISPLAY[lang], NIVEAU_VALUES, key="niveau",
            )

        c4, c5 = st.columns(2)
        with c4:
            zone_val = _sel(
                t("lbl_zone_residence", lang), ZONE_DISPLAY[lang], ZONE_VALUES, key="zone",
            )
        with c5:
            sa_premiere_consult = st.number_input(
                t("lbl_sa_premiere_consult", lang),
                min_value=1.0, max_value=14.0, value=9.0, step=1.0, key="sa",
            )

        st.divider()

        # ── Step 2: Clinical measurements ─────────────────────────────────────
        _section("2", t("step2_title", lang))
        c6, c7, c8 = st.columns(3)
        with c6:
            imc = st.number_input(
                t("lbl_imc", lang),
                min_value=12.0, max_value=60.0, value=25.0, step=0.1, key="imc",
            )
        with c7:
            ta_systolique = st.number_input(
                t("lbl_ta_systolique", lang),
                min_value=70.0, max_value=220.0, value=118.0, step=1.0, key="tas",
            )
        with c8:
            ta_diastolique = st.number_input(
                t("lbl_ta_diastolique", lang),
                min_value=40.0, max_value=140.0, value=72.0, step=1.0, key="tad",
            )

        st.divider()

        # ── Step 3: Medical history / risk factors ────────────────────────────
        # 10 binary variables arranged in uniform rows of 5
        _section("3", t("step3_title", lang))

        r1 = st.columns(5)
        with r1[0]:
            hta_val = _sel(t("lbl_hta_chronique", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "hta")
        with r1[1]:
            sedentarite_val = _sel(t("lbl_sedentarite", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "sed")
        with r1[2]:
            tabagisme_val = _sel(t("lbl_tabagisme", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "tab")
        with r1[3]:
            alcoolisme_val = _sel(t("lbl_alcoolisme", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "alc")
        with r1[4]:
            sopk_val = _sel(t("lbl_sopk", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "sopk")

        r2 = st.columns(5)
        with r2[0]:
            atcd_gdm_val = _sel(t("lbl_atcd_gdm", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "gdm")
        with r2[1]:
            atcd_macrosomie_val = _sel(t("lbl_atcd_macrosomie", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "mac")
        with r2[2]:
            atcd_preeclampsie_val = _sel(t("lbl_atcd_preeclampsie", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "pre")
        with r2[3]:
            atcd_familial_val = _sel(t("lbl_atcd_familial_diabete_1er_deg", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "fam")
        with r2[4]:
            grossesse_multiple_val = _sel(t("lbl_grossesse_multiple", lang), OUI_NON_DISPLAY[lang], OUI_NON_VALUES, "gro")

        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
        submitted = st.form_submit_button(t("predict_button", lang), use_container_width=True)

    # ── Run prediction ─────────────────────────────────────────────────────────
    if submitted:
        payload: dict[str, Any] = {
            "age_maternel":                   age_maternel,
            "parite":                         parite_val,
            "niveau_etude":                   niveau_val,
            "zone_residence":                 zone_val,
            "imc":                            imc,
            "ta_systolique":                  ta_systolique,
            "ta_diastolique":                 ta_diastolique,
            "hta_chronique":                  hta_val,
            "sedentarite":                    sedentarite_val,
            "tabagisme":                      tabagisme_val,
            "alcoolisme":                     alcoolisme_val,
            "atcd_gdm":                       atcd_gdm_val,
            "atcd_macrosomie":                atcd_macrosomie_val,
            "atcd_preeclampsie":              atcd_preeclampsie_val,
            "atcd_familial_diabete_1er_deg":  atcd_familial_val,
            "sopk":                           sopk_val,
            "grossesse_multiple":             grossesse_multiple_val,
            "sa_premiere_consult":            sa_premiere_consult,
        }

        try:
            results = predictor.predict(
                payload, model="logistic_regression", threshold=threshold, strict=True,
            )
            result = results[0]
            st.session_state["last_prediction"] = result
            st.session_state["last_payload"] = payload
            render_result_card(lang, result, threshold)
            with st.expander(t("prediction_values_expander", lang)):
                st.dataframe(pd.DataFrame([payload]), use_container_width=True)
        except Exception as exc:
            st.error(f"[{type(exc).__name__}] {exc}")

    # ── Persist last result ────────────────────────────────────────────────────
    if "last_prediction" in st.session_state and not submitted:
        st.divider()
        st.markdown(f"**{t('result_last', lang)}**")
        render_result_card(lang, st.session_state["last_prediction"], threshold)


# ══════════════════════════════════════════════════════════════════════════════
# MODEL INFO
# ══════════════════════════════════════════════════════════════════════════════

def page_model_info(
    lang: str,
    metrics: dict[str, Any],
    metadata: dict[str, Any],
    confusion_matrix_path: Path,
) -> None:
    render_page_header(t("model_title", lang), t("model_subtitle", lang))
    render_medical_disclaimer(lang)

    project      = metadata.get("project", {})
    selected     = metadata.get("selected_model", {})
    thresholding = metadata.get("thresholding", {})
    threshold_val = thresholding.get("decision_threshold", 0.06)

    # ── Project / selected model — equal-height HTML cards ────────────────────
    proj_name = "Projet DG — Diabète gestationnel" if lang == "fr" else "Projet DG — Gestational Diabetes"
    proj_body = project.get("objective", "")
    proj_foot = f"Version {project.get('version', '1.0')} · {project.get('status', 'validated')}"

    sel_name  = selected.get("name", "Logistic Regression")
    sel_body  = selected.get("rationale", "")
    sel_foot  = (f"Seuil : {threshold_val:.0%}" if lang == "fr" else f"Threshold: {threshold_val:.0%}")

    proj_eyebrow = t("model_project_card", lang).upper()
    sel_eyebrow  = t("model_selected_card", lang).upper()

    render_info_cards([
        (proj_eyebrow, proj_name, proj_body, proj_foot),
        (sel_eyebrow,  sel_name,  sel_body,  sel_foot),
    ])

    # ── Performance metrics — two HTML rows of 4 ──────────────────────────────
    if metrics:
        st.markdown(
            f"<div style='margin:1.4rem 0 0.6rem;font-weight:650;font-size:1.05rem;color:#0F172A;'>"
            f"{t('model_perf_title', lang)}</div>",
            unsafe_allow_html=True,
        )

        row1 = [
            (f"{metrics.get('AUC_ROC', 0):.3f}",   "AUC ROC",                                            ""),
            (f"{metrics.get('AUC_PR', 0):.3f}",    "AUC PR",                                             ""),
            (f"{metrics.get('sensibilite', 0):.1%}", "Sensibilité" if lang == "fr" else "Sensitivity",   ""),
            (f"{metrics.get('specificite', 0):.1%}", "Spécificité" if lang == "fr" else "Specificity",   ""),
        ]
        row2 = [
            (f"{metrics.get('VPP', 0):.1%}",            "VPP" if lang == "fr" else "PPV",                ""),
            (f"{metrics.get('VPN', 0):.1%}",            "VPN" if lang == "fr" else "NPV",                ""),
            (f"{metrics.get('F1_score', 0):.3f}",       "F1-score",                                      ""),
            (f"{metrics.get('balanced_accuracy', 0):.3f}",
             "Acc. équilibrée" if lang == "fr" else "Balanced Acc.",                                      ""),
        ]
        render_metric_row(row1, cols=4)
        render_metric_row(row2, cols=4)

        # TP / FP / TN / FN table
        st.markdown(
            f"<div style='margin:1rem 0 0.35rem;font-size:0.9rem;color:#64748B;'>"
            f"{'Effectifs de la matrice de confusion' if lang == 'fr' else 'Confusion matrix counts'}"
            f"</div>",
            unsafe_allow_html=True,
        )
        conf_df = pd.DataFrame({
            "TP": [int(metrics.get("TP", 0))],
            "FP": [int(metrics.get("FP", 0))],
            "TN": [int(metrics.get("TN", 0))],
            "FN": [int(metrics.get("FN", 0))],
        })
        st.dataframe(conf_df, use_container_width=True, hide_index=True)
    else:
        st.warning(t("model_no_metrics", lang))

    # ── Confusion matrix image ─────────────────────────────────────────────────
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    st.markdown(
        f"<div style='font-weight:650;font-size:1.05rem;color:#0F172A;margin-bottom:0.6rem;'>"
        f"{t('model_confusion_title', lang)}</div>",
        unsafe_allow_html=True,
    )
    if confusion_matrix_path.exists():
        try:
            st.image(str(confusion_matrix_path), use_container_width=True)
        except Exception:
            st.info(t("model_no_confusion", lang))
    else:
        st.info(t("model_no_confusion", lang))

    # ── Candidate models table ─────────────────────────────────────────────────
    candidates = metadata.get("candidate_models", [])
    if candidates:
        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
        st.markdown(
            f"<div style='font-weight:650;font-size:1.05rem;color:#0F172A;margin-bottom:0.6rem;'>"
            f"{t('model_candidates_title', lang)}</div>",
            unsafe_allow_html=True,
        )
        cand_df = pd.DataFrame(candidates)
        keep = [c for c in ["name", "AUC_ROC", "AUC_PR", "Brier_Score", "selected"] if c in cand_df.columns]
        st.dataframe(cand_df[keep], use_container_width=True, hide_index=True)

    # ── External validation ────────────────────────────────────────────────────
    ext_val = metadata.get("external_validation", {})
    if ext_val:
        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
        st.markdown(
            f"<div style='font-weight:650;font-size:1.05rem;color:#0F172A;margin-bottom:0.6rem;'>"
            f"{t('model_external_title', lang)}</div>",
            unsafe_allow_html=True,
        )
        for cohort_key, cohort_data in ext_val.items():
            if isinstance(cohort_data, dict):
                with st.container(border=True):
                    st.markdown(f"**{cohort_key}**")
                    for k, v in cohort_data.items():
                        st.markdown(f"- {k} : `{v}`")


# ══════════════════════════════════════════════════════════════════════════════
# DEMO GUIDE
# ══════════════════════════════════════════════════════════════════════════════

def page_demo_guide(lang: str) -> None:
    render_page_header(t("guide_title", lang), t("guide_subtitle", lang))

    step_keys = [
        "guide_step1", "guide_step2", "guide_step3",
        "guide_step4", "guide_step5", "guide_step6",
    ]

    # Build step HTML block — all steps share consistent height via flex
    steps_html = '<div class="dg-step-grid">'
    for i, key in enumerate(step_keys, start=1):
        step_title, step_text = t(key, lang)
        steps_html += f"""
        <div class="dg-step">
            <span class="dg-step-num">{i}</span>
            <div class="dg-step-body">
                <h4>{step_title}</h4>
                <p>{step_text}</p>
            </div>
        </div>"""
    steps_html += "</div>"

    # Build side panel HTML
    cred_title   = t("guide_access_title",  lang)
    talk_title   = t("guide_talking_title", lang)
    samp_title   = t("guide_samples_title", lang)
    credentials  = t("guide_credentials",   lang).replace("`", "<code>").replace("**", "<strong>") \
                    .replace("</strong>", "</strong>")  # crude md → html for code blocks
    # Actually let's just keep it simple with markdown rendering via st.markdown
    # We'll use native st for the side panel to keep markdown support

    left, right = st.columns([3, 2], gap="large")

    with left:
        st.markdown(steps_html, unsafe_allow_html=True)

    with right:
        with st.container(border=True):
            st.markdown(f"**{cred_title}**")
            st.markdown(t("guide_credentials", lang))

        with st.container(border=True):
            st.markdown(f"**{talk_title}**")
            st.write(t("guide_talking", lang))

        with st.container(border=True):
            st.markdown(f"**{samp_title}**")
            for sample_key in ["guide_sample_high", "guide_sample_low"]:
                label, values = t(sample_key, lang)
                st.markdown(
                    f'<div class="dg-sample"><strong>{label}</strong>'
                    f'<span>{values}</span></div>',
                    unsafe_allow_html=True,
                )

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    render_medical_disclaimer(lang)


# ══════════════════════════════════════════════════════════════════════════════
# TEAM
# ══════════════════════════════════════════════════════════════════════════════

def page_team(lang: str) -> None:
    render_page_header(t("team_title", lang), t("team_subtitle", lang))

    team_fields = [
        ("team_students_label",    "team_students_value"),
        ("team_supervisors_label", "team_supervisors_value"),
        ("team_institution_label", "team_institution_value"),
        ("team_dept_label",        "team_dept_value"),
        ("team_project_label",     "team_project_value"),
    ]

    sep = " :" if lang == "fr" else ":"

    rows_html = ""
    for lbl_key, val_key in team_fields:
        rows_html += (
            f'<div class="dg-team-row">'
            f'<span class="dg-team-label">{t(lbl_key, lang)}{sep}</span>'
            f'<span class="dg-team-value">{t(val_key, lang)}</span>'
            f'</div>'
        )

    st.markdown(
        f'<div class="dg-team-card">{rows_html}</div>',
        unsafe_allow_html=True,
    )

    render_compliance_box(lang)
