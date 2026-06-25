"""Hospital-grade CSS theme for the Projet DG Streamlit UI.

Inject once via inject_medical_styles().  All cards, metrics and layout
components use the .dg-* CSS grid system so siblings in a row are always
the same height — critical for projection/presentation quality.
"""

from __future__ import annotations

import streamlit as st

# ── Palette ────────────────────────────────────────────────────────────────────
PRIMARY      = "#2563EB"
SECONDARY    = "#10B981"
BG           = "#F8FAFC"
TEXT         = "#0F172A"
MUTED        = "#64748B"
CARD_BG      = "#FFFFFF"
ACCENT_BG    = "#EFF6FF"
BORDER       = "#E2E8F0"
SIDEBAR_BG   = "#F1F7FB"
DANGER       = "#DC2626"
WARNING_BG   = "#FFFBEB"
WARNING_BORDER = "#FDE68A"
WARNING_TEXT = "#92400E"


def inject_medical_styles() -> None:
    """Inject the full CSS theme into the Streamlit app."""
    st.markdown(
        f"""
        <style>
        /* ═══════════════════════════════════════════════════════════════════
           ROOT & GLOBAL
        ═══════════════════════════════════════════════════════════════════ */
        :root {{
            --primary:   {PRIMARY};
            --secondary: {SECONDARY};
            --bg:        {BG};
            --text:      {TEXT};
            --muted:     {MUTED};
            --card:      {CARD_BG};
            --border:    {BORDER};
            --danger:    {DANGER};
            /* Design tokens — change here, applies everywhere */
            --radius:    12px;
            --shadow:    0 2px 12px rgba(15, 23, 42, 0.06);
            --shadow-lg: 0 8px 32px rgba(15, 23, 42, 0.10);
            --pad:       1.5rem;
            --gap:       1rem;
        }}

        /* ── App shell ──────────────────────────────────────────────────── */
        [data-testid="stAppViewContainer"] {{
            background-color: {BG};
            color: {TEXT};
        }}
        [data-testid="stHeader"] {{
            background: rgba(248,250,252,0.92);
            border-bottom: 1px solid {BORDER};
            backdrop-filter: blur(12px);
        }}
        .block-container {{
            padding-top: 1.75rem;
            padding-bottom: 3rem;
            max-width: 1180px;
        }}

        /* ── Sidebar ────────────────────────────────────────────────────── */
        [data-testid="stSidebar"] {{
            background-color: {SIDEBAR_BG};
            border-right: 1px solid {BORDER};
            box-shadow: 6px 0 20px rgba(15,23,42,0.04);
        }}
        [data-testid="stSidebar"]::before {{
            content: "";
            display: block;
            height: 5px;
            background: linear-gradient(90deg, {PRIMARY} 0%, {SECONDARY} 100%);
        }}
        [data-testid="stSidebar"] .stRadio label {{
            font-weight: 500;
            font-size: 0.97rem;
            color: #334155;
            border-radius: 9px;
            padding: 0.4rem 0.65rem;
            transition: background 130ms ease, color 130ms ease, transform 130ms ease;
        }}
        [data-testid="stSidebar"] .stRadio label:hover {{
            color: {PRIMARY};
            background-color: rgba(255,255,255,0.80);
            transform: translateX(3px);
        }}
        [data-testid="stSidebar"] .stRadio label:has(input:checked) {{
            color: {PRIMARY};
            background-color: {CARD_BG};
            box-shadow: 0 3px 12px rgba(37,99,235,0.12);
        }}

        /* ── Typography ─────────────────────────────────────────────────── */
        h1 {{
            color: {TEXT};
            font-size: 2.1rem;
            font-weight: 750;
            letter-spacing: -0.025em;
        }}
        h1::after {{
            content: "";
            display: block;
            width: 72px;
            height: 4px;
            margin-top: 0.6rem;
            border-radius: 999px;
            background: linear-gradient(90deg, {PRIMARY} 0%, {SECONDARY} 100%);
        }}
        h2, h3 {{ color: {TEXT}; }}

        /* ═══════════════════════════════════════════════════════════════════
           PAGE HEADER
        ═══════════════════════════════════════════════════════════════════ */
        .page-intro {{
            margin: 0.25rem 0 1.6rem;
        }}
        .page-intro h2 {{
            margin: 0 0 0.4rem;
            color: {TEXT};
            font-size: 1.75rem;
            font-weight: 700;
            letter-spacing: -0.02em;
        }}
        .page-intro p {{
            margin: 0;
            color: {MUTED};
            font-size: 1.05rem;
            line-height: 1.55;
            max-width: 820px;
        }}

        /* ═══════════════════════════════════════════════════════════════════
           DISCLAIMER BANNERS
        ═══════════════════════════════════════════════════════════════════ */
        .medical-disclaimer {{
            background-color: {ACCENT_BG};
            border-left: 4px solid {PRIMARY};
            border-radius: 8px;
            padding: 0.9rem 1.25rem;
            margin-bottom: 1.6rem;
            color: {TEXT};
            font-size: 1rem;
            line-height: 1.5;
            box-shadow: 0 2px 10px rgba(37,99,235,0.06);
        }}
        .disclaimer-box {{
            background: {WARNING_BG};
            border: 1px solid {WARNING_BORDER};
            border-radius: var(--radius);
            padding: var(--pad);
            color: {WARNING_TEXT};
            font-size: 0.95rem;
            line-height: 1.55;
            margin-top: 1.25rem;
        }}

        /* ═══════════════════════════════════════════════════════════════════
           EQUAL-HEIGHT CARD GRID SYSTEM
           All cards in the same row use a single HTML block — the browser
           guarantees equal height via CSS grid / align-items: stretch.
        ═══════════════════════════════════════════════════════════════════ */

        /* Generic equal-column grid */
        .dg-card-grid {{
            display: grid;
            gap: var(--gap);
            align-items: stretch;
            margin-bottom: 1.25rem;
        }}
        .dg-card-grid.cols-2 {{ grid-template-columns: repeat(2, 1fr); }}
        .dg-card-grid.cols-3 {{ grid-template-columns: repeat(3, 1fr); }}
        .dg-card-grid.cols-4 {{ grid-template-columns: repeat(4, 1fr); }}

        /* Base card */
        .dg-card {{
            display: flex;
            flex-direction: column;
            background: {CARD_BG};
            border: 1px solid {BORDER};
            border-radius: var(--radius);
            padding: var(--pad);
            box-shadow: var(--shadow);
            min-height: 170px;
        }}
        .dg-card.accent-top {{
            border-top: 3px solid {PRIMARY};
        }}
        .dg-card-number {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 28px;
            height: 28px;
            border-radius: 8px;
            background: {ACCENT_BG};
            color: {PRIMARY};
            font-weight: 700;
            font-size: 0.85rem;
            margin-bottom: 0.75rem;
            flex-shrink: 0;
        }}
        .dg-card h3 {{
            margin: 0 0 0.5rem;
            color: {TEXT};
            font-size: 1.05rem;
            font-weight: 650;
        }}
        .dg-card p {{
            margin: 0;
            color: {MUTED};
            font-size: 0.95rem;
            line-height: 1.5;
            flex-grow: 1;
        }}
        .dg-card .dg-badge {{
            display: inline-block;
            align-self: flex-start;
            margin-top: 1rem;
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
            background: #ECFDF5;
            color: #047857;
            font-size: 0.75rem;
            font-weight: 600;
        }}

        /* ── Info card (model page project/selected) ─────────────────────── */
        .dg-info-card {{
            display: flex;
            flex-direction: column;
            background: {CARD_BG};
            border: 1px solid {BORDER};
            border-top: 3px solid {PRIMARY};
            border-radius: var(--radius);
            padding: var(--pad);
            box-shadow: var(--shadow);
            min-height: 140px;
        }}
        .dg-info-card .dg-info-eyebrow {{
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: {PRIMARY};
            margin-bottom: 0.5rem;
        }}
        .dg-info-card .dg-info-title {{
            font-size: 1.1rem;
            font-weight: 700;
            color: {TEXT};
            margin-bottom: 0.5rem;
        }}
        .dg-info-card .dg-info-body {{
            font-size: 0.92rem;
            color: {MUTED};
            line-height: 1.5;
            flex-grow: 1;
        }}
        .dg-info-card .dg-info-footer {{
            font-size: 0.8rem;
            color: {MUTED};
            margin-top: 0.75rem;
            padding-top: 0.6rem;
            border-top: 1px solid {BORDER};
        }}

        /* ═══════════════════════════════════════════════════════════════════
           METRIC TILES (equal-height grid)
        ═══════════════════════════════════════════════════════════════════ */
        .dg-metric-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: var(--gap);
            margin-bottom: 1.25rem;
        }}
        .dg-metric {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            background: {CARD_BG};
            border: 1px solid {BORDER};
            border-radius: var(--radius);
            padding: 1.4rem 1rem;
            box-shadow: var(--shadow);
            min-height: 110px;
            text-align: center;
        }}
        .dg-metric .m-value {{
            font-size: 2rem;
            font-weight: 750;
            color: {PRIMARY};
            line-height: 1;
            letter-spacing: -0.02em;
        }}
        .dg-metric .m-label {{
            font-size: 0.92rem;
            font-weight: 600;
            color: {TEXT};
            margin-top: 0.45rem;
        }}
        .dg-metric .m-hint {{
            font-size: 0.78rem;
            color: {MUTED};
            margin-top: 0.25rem;
        }}

        /* Variant: 8-tile grid for model performance page */
        .dg-metric-grid.cols-8 {{
            grid-template-columns: repeat(4, 1fr);
        }}

        /* ═══════════════════════════════════════════════════════════════════
           RESULT CARD
        ═══════════════════════════════════════════════════════════════════ */
        .result-card {{
            display: grid;
            grid-template-columns: 200px 1fr;
            gap: 2rem;
            align-items: center;
            padding: var(--pad) calc(var(--pad) * 1.2);
            background: {CARD_BG};
            border: 1px solid {BORDER};
            border-left: 6px solid {SECONDARY};
            border-radius: var(--radius);
            box-shadow: var(--shadow);
            margin: 1rem 0;
        }}
        .result-card.risk-high {{
            border-left-color: {DANGER};
        }}
        .result-prob-col {{
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            padding-right: 1.5rem;
            border-right: 1px solid {BORDER};
        }}
        .result-kicker {{
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: {MUTED};
            margin-bottom: 0.3rem;
        }}
        .result-value {{
            font-size: 3rem;
            font-weight: 800;
            line-height: 1;
            letter-spacing: -0.03em;
        }}
        .result-value.high {{ color: {DANGER}; }}
        .result-value.low  {{ color: {SECONDARY}; }}
        .result-info-col h3 {{
            font-size: 1.35rem;
            font-weight: 700;
            margin: 0 0 0.5rem;
            color: {TEXT};
        }}
        .result-info-col p {{
            font-size: 0.97rem;
            color: #334155;
            margin: 0 0 0.6rem;
            line-height: 1.5;
        }}
        .result-info-col .result-meta {{
            font-size: 0.82rem;
            color: {MUTED};
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
        }}

        /* ═══════════════════════════════════════════════════════════════════
           DEMO GUIDE STEPS
        ═══════════════════════════════════════════════════════════════════ */
        .dg-step-grid {{
            display: grid;
            grid-template-columns: 1fr;
            gap: 0.75rem;
        }}
        .dg-step {{
            display: flex;
            gap: 1rem;
            align-items: flex-start;
            background: {CARD_BG};
            border: 1px solid {BORDER};
            border-radius: var(--radius);
            padding: 1.1rem 1.25rem;
            box-shadow: var(--shadow);
        }}
        .dg-step-num {{
            display: flex;
            align-items: center;
            justify-content: center;
            min-width: 32px;
            height: 32px;
            background: {ACCENT_BG};
            border-radius: 8px;
            color: {PRIMARY};
            font-weight: 700;
            font-size: 0.9rem;
            flex-shrink: 0;
        }}
        .dg-step-body h4 {{
            margin: 0 0 0.25rem;
            font-size: 1rem;
            font-weight: 650;
            color: {TEXT};
        }}
        .dg-step-body p {{
            margin: 0;
            font-size: 0.93rem;
            color: {MUTED};
            line-height: 1.45;
        }}

        /* Side panel cards (credentials, tips, samples) */
        .dg-side-card {{
            background: {CARD_BG};
            border: 1px solid {BORDER};
            border-radius: var(--radius);
            padding: 1.2rem 1.3rem;
            box-shadow: var(--shadow);
            margin-bottom: 0.85rem;
        }}
        .dg-side-card h4 {{
            margin: 0 0 0.6rem;
            font-size: 0.98rem;
            font-weight: 650;
            color: {TEXT};
        }}
        .dg-side-card p, .dg-side-card li {{
            font-size: 0.92rem;
            color: {MUTED};
            line-height: 1.5;
        }}
        .dg-sample {{
            padding: 0.6rem 0;
            border-bottom: 1px solid {BORDER};
        }}
        .dg-sample:last-child {{ border-bottom: none; }}
        .dg-sample strong {{
            font-size: 0.93rem;
            color: {TEXT};
        }}
        .dg-sample span {{
            display: block;
            font-size: 0.83rem;
            color: {MUTED};
            margin-top: 0.15rem;
        }}

        /* ═══════════════════════════════════════════════════════════════════
           TEAM PAGE
        ═══════════════════════════════════════════════════════════════════ */
        .dg-team-card {{
            background: {CARD_BG};
            border: 1px solid {BORDER};
            border-top: 3px solid {PRIMARY};
            border-radius: var(--radius);
            padding: var(--pad) calc(var(--pad) * 1.25);
            box-shadow: var(--shadow);
            max-width: 680px;
            margin: 0 auto 1.5rem;
        }}
        .dg-team-row {{
            display: flex;
            align-items: baseline;
            gap: 0.6rem;
            padding: 0.65rem 0;
            border-bottom: 1px solid {BORDER};
            font-size: 1.02rem;
        }}
        .dg-team-row:last-child {{ border-bottom: none; }}
        .dg-team-label {{
            min-width: 220px;
            font-weight: 650;
            color: {TEXT};
            flex-shrink: 0;
        }}
        .dg-team-value {{
            color: {MUTED};
        }}

        /* ═══════════════════════════════════════════════════════════════════
           FORM CARD (prediction page)
        ═══════════════════════════════════════════════════════════════════ */
        div[data-testid="stForm"] {{
            background-color: {CARD_BG};
            border: 1px solid {BORDER};
            border-radius: var(--radius);
            padding: var(--pad) calc(var(--pad) * 1.1);
            box-shadow: var(--shadow);
        }}
        .form-section-header {{
            font-size: 1.05rem;
            font-weight: 650;
            color: {TEXT};
            padding: 0.5rem 0 0.75rem;
            border-bottom: 2px solid {ACCENT_BG};
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }}
        .form-section-num {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 24px;
            height: 24px;
            background: {PRIMARY};
            color: white;
            border-radius: 50%;
            font-size: 0.8rem;
            font-weight: 700;
            flex-shrink: 0;
        }}

        /* ── Inputs ──────────────────────────────────────────────────────── */
        [data-testid="stNumberInput"] input,
        [data-testid="stTextInput"] input {{
            border-radius: 8px;
            font-size: 1rem;
        }}
        [data-testid="stNumberInput"] input:focus,
        [data-testid="stTextInput"] input:focus {{
            border-color: {PRIMARY};
            box-shadow: 0 0 0 3px rgba(37,99,235,0.12);
        }}

        /* ── Buttons ─────────────────────────────────────────────────────── */
        .stButton > button,
        .stDownloadButton > button,
        [data-testid="stFormSubmitButton"] > button {{
            background-color: {PRIMARY};
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            font-size: 1rem;
            padding: 0.6rem 1.2rem;
            transition: background 140ms ease, box-shadow 140ms ease;
        }}
        .stButton > button:hover,
        .stDownloadButton > button:hover,
        [data-testid="stFormSubmitButton"] > button:hover {{
            background-color: #1D4ED8;
            color: white;
            box-shadow: 0 4px 14px rgba(37,99,235,0.25);
        }}

        /* ── Alerts ──────────────────────────────────────────────────────── */
        [data-testid="stAlert"] {{
            border-radius: var(--radius);
            font-size: 0.97rem;
        }}

        /* ── Data tables ─────────────────────────────────────────────────── */
        [data-testid="stDataFrame"] {{
            border: 1px solid {BORDER};
            border-radius: var(--radius);
        }}

        /* ── Divider ─────────────────────────────────────────────────────── */
        hr {{ border-color: {BORDER}; margin: 1.4rem 0; }}

        /* ═══════════════════════════════════════════════════════════════════
           LOGIN CARD
        ═══════════════════════════════════════════════════════════════════ */
        .st-key-login_card {{
            max-width: 820px;
            margin: 9vh auto 0;
            background-color: {CARD_BG};
            border: 1px solid {BORDER};
            border-top: 4px solid {PRIMARY};
            border-radius: 14px;
            padding: 2.25rem 2.25rem 2rem;
            box-shadow: var(--shadow-lg);
        }}
        .st-key-login_card [data-testid="stColumn"]:last-child {{
            border-left: 1px solid {BORDER};
            padding-left: 2rem;
        }}
        .login-logo-text {{
            font-size: 2.2rem;
            font-weight: 800;
            color: {PRIMARY};
            letter-spacing: -0.035em;
            line-height: 1;
        }}
        .login-logo-sub {{
            font-size: 0.8rem;
            color: {SECONDARY};
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.07em;
            margin-top: 0.2rem;
        }}
        .login-title {{
            font-size: 1.3rem;
            font-weight: 700;
            color: {TEXT};
            margin-top: 1rem;
            line-height: 1.35;
        }}
        .login-subtitle {{
            font-size: 0.92rem;
            color: {MUTED};
            margin-top: 0.25rem;
        }}
        .login-disclaimer {{
            text-align: center;
            font-size: 0.79rem;
            color: {MUTED};
            margin-top: 1.25rem;
            padding-top: 1rem;
            border-top: 1px solid {BORDER};
        }}
        .st-key-login_card [data-testid="stButton"] button {{
            padding: 0.7rem 1.2rem;
            font-size: 1rem;
        }}

        /* ═══════════════════════════════════════════════════════════════════
           NATIVE STREAMLIT CONTAINER override
           st.container(border=True) — ensure consistent card feel
        ═══════════════════════════════════════════════════════════════════ */
        [data-testid="stVerticalBlockBorderWrapper"] > div {{
            border-radius: var(--radius) !important;
            border-color: {BORDER} !important;
            box-shadow: var(--shadow);
            padding: var(--pad) !important;
        }}

        /* ═══════════════════════════════════════════════════════════════════
           RESPONSIVE
        ═══════════════════════════════════════════════════════════════════ */
        @media (max-width: 900px) {{
            .dg-card-grid.cols-4 {{ grid-template-columns: repeat(2, 1fr); }}
            .dg-metric-grid      {{ grid-template-columns: repeat(2, 1fr); }}
            .result-card         {{ grid-template-columns: 1fr; gap: 1rem; }}
            .result-prob-col     {{ border-right: none; border-bottom: 1px solid {BORDER}; padding-right: 0; padding-bottom: 1rem; }}
            .dg-team-label       {{ min-width: 160px; }}
            h1                   {{ font-size: 1.7rem; }}
            .page-intro h2       {{ font-size: 1.45rem; }}
        }}
        @media (max-width: 640px) {{
            .dg-card-grid.cols-2,
            .dg-card-grid.cols-3,
            .dg-card-grid.cols-4 {{ grid-template-columns: 1fr; }}
            .block-container     {{ padding-left: 0.75rem; padding-right: 0.75rem; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
