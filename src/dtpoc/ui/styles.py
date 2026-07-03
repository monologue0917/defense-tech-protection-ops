"""Shared Streamlit styling for the portfolio UI."""

from __future__ import annotations

BACKGROUND = "#F6F8FB"
SURFACE = "#FFFFFF"
NAVY = "#0B1F3A"
BLUE = "#2563EB"
GREEN = "#16A34A"
ORANGE = "#F59E0B"
RED = "#DC2626"
GRAY = "#64748B"
BORDER = "#E2E8F0"
TEXT = "#0F172A"
MUTED_TEXT = "#64748B"


def inject_global_css() -> None:
    """Inject Streamlit-native enterprise dashboard styling."""
    import streamlit as st

    st.markdown(
        f"""
        <style>
        :root {{
            --dtp-bg: {BACKGROUND};
            --dtp-surface: {SURFACE};
            --dtp-navy: {NAVY};
            --dtp-blue: {BLUE};
            --dtp-green: {GREEN};
            --dtp-orange: {ORANGE};
            --dtp-red: {RED};
            --dtp-gray: {GRAY};
            --dtp-border: {BORDER};
            --dtp-text: {TEXT};
            --dtp-muted: {MUTED_TEXT};
        }}

        .stApp {{
            background: var(--dtp-bg);
            color: var(--dtp-text);
        }}

        .block-container {{
            padding-top: 1.6rem;
            padding-bottom: 3rem;
            max-width: 1440px;
        }}

        [data-testid="stSidebar"] {{
            background: var(--dtp-navy);
        }}

        [data-testid="stSidebar"] * {{
            color: #E5EEF9;
        }}

        .dtp-page-header {{
            background: linear-gradient(135deg, #FFFFFF 0%, #F8FAFC 100%);
            border: 1px solid var(--dtp-border);
            border-left: 5px solid var(--dtp-blue);
            border-radius: 8px;
            padding: 1.15rem 1.25rem;
            margin-bottom: 1rem;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05);
        }}

        .dtp-page-eyebrow {{
            color: var(--dtp-blue);
            font-size: 0.76rem;
            font-weight: 800;
            letter-spacing: 0;
            text-transform: uppercase;
            margin-bottom: 0.35rem;
        }}

        .dtp-page-title {{
            color: var(--dtp-navy);
            font-size: 1.72rem;
            font-weight: 800;
            line-height: 1.25;
            margin: 0;
        }}

        .dtp-page-subtitle {{
            color: var(--dtp-muted);
            font-size: 0.92rem;
            line-height: 1.55;
            margin-top: 0.45rem;
            margin-bottom: 0;
        }}

        .dtp-section-title {{
            margin-top: 1.35rem;
            margin-bottom: 0.75rem;
        }}

        .dtp-section-title h2 {{
            color: var(--dtp-navy);
            font-size: 1.08rem;
            font-weight: 800;
            margin: 0;
            line-height: 1.35;
        }}

        .dtp-section-title p {{
            color: var(--dtp-muted);
            font-size: 0.86rem;
            margin: 0.2rem 0 0;
            line-height: 1.5;
        }}

        .dtp-kpi-card {{
            min-height: 108px;
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-left: 4px solid var(--dtp-blue);
            border-radius: 8px;
            padding: 0.95rem 1rem;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05);
        }}

        .dtp-kpi-card.neutral {{ border-left-color: var(--dtp-blue); }}
        .dtp-kpi-card.success {{ border-left-color: var(--dtp-green); }}
        .dtp-kpi-card.warning {{ border-left-color: var(--dtp-orange); }}
        .dtp-kpi-card.danger {{ border-left-color: var(--dtp-red); }}

        .dtp-kpi-label {{
            color: var(--dtp-muted);
            font-size: 0.76rem;
            font-weight: 750;
            letter-spacing: 0;
            margin-bottom: 0.35rem;
        }}

        .dtp-kpi-value {{
            color: var(--dtp-navy);
            font-size: 1.78rem;
            line-height: 1.15;
            font-weight: 850;
        }}

        .dtp-kpi-helper {{
            color: var(--dtp-muted);
            font-size: 0.78rem;
            line-height: 1.4;
            margin-top: 0.35rem;
        }}

        .dtp-badge {{
            display: inline-flex;
            align-items: center;
            border-radius: 999px;
            border: 1px solid var(--dtp-border);
            padding: 0.15rem 0.5rem;
            margin: 0.08rem 0.18rem 0.08rem 0;
            font-size: 0.73rem;
            font-weight: 750;
            line-height: 1.3;
            white-space: nowrap;
        }}

        .dtp-badge-neutral {{
            color: var(--dtp-blue);
            background: #EFF6FF;
            border-color: #BFDBFE;
        }}

        .dtp-badge-success {{
            color: #166534;
            background: #DCFCE7;
            border-color: #BBF7D0;
        }}

        .dtp-badge-warning {{
            color: #92400E;
            background: #FEF3C7;
            border-color: #FDE68A;
        }}

        .dtp-badge-danger {{
            color: #991B1B;
            background: #FEE2E2;
            border-color: #FECACA;
        }}

        .dtp-info-panel {{
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-left: 4px solid var(--dtp-blue);
            border-radius: 8px;
            padding: 0.9rem 1rem;
            margin: 0.75rem 0 1rem;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
        }}

        .dtp-info-panel.info {{ border-left-color: var(--dtp-blue); }}
        .dtp-info-panel.success {{ border-left-color: var(--dtp-green); }}
        .dtp-info-panel.warning {{ border-left-color: var(--dtp-orange); }}
        .dtp-info-panel.danger {{ border-left-color: var(--dtp-red); }}

        .dtp-info-title {{
            color: var(--dtp-navy);
            font-size: 0.9rem;
            font-weight: 800;
            margin-bottom: 0.25rem;
        }}

        .dtp-info-body {{
            color: var(--dtp-muted);
            font-size: 0.84rem;
            line-height: 1.55;
        }}

        [data-testid="stMetric"] {{
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-radius: 8px;
            padding: 0.75rem 0.85rem;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
        }}

        [data-testid="stDataFrame"] {{
            border: 1px solid var(--dtp-border);
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
        }}

        [data-testid="stTabs"] button {{
            font-weight: 700;
        }}

        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] > div,
        textarea {{
            border-radius: 8px;
        }}

        .dtp-footer-note {{
            color: var(--dtp-muted);
            border-top: 1px solid var(--dtp-border);
            padding-top: 0.85rem;
            margin-top: 1.5rem;
            font-size: 0.86rem;
            line-height: 1.55;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
