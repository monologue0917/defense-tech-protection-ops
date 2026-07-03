"""Shared Streamlit styling for the portfolio UI."""

from __future__ import annotations

BACKGROUND = "#F5F7FB"
SURFACE = "#FFFFFF"
SURFACE_SOFT = "#F8FAFC"
SURFACE_WARM = "#FFF8ED"
BORDER = "#E2E8F0"
BORDER_STRONG = "#CBD5E1"
TEXT = "#0B1220"
MUTED_TEXT = "#64748B"
NAVY = "#07172E"
BLUE = "#1F5EFF"
BLUE_SOFT = "#EAF1FF"
GREEN = "#16845A"
AMBER = "#B7791F"
RED = "#C2413A"
SHADOW = "0 14px 32px rgba(15, 23, 42, 0.08)"
SHADOW_SOFT = "0 1px 2px rgba(15, 23, 42, 0.06)"


def inject_global_css() -> None:
    """Inject UI v2 enterprise dashboard styling."""
    import streamlit as st

    st.markdown(
        f"""
        <style>
        :root {{
            --dtp-bg: {BACKGROUND};
            --dtp-surface: {SURFACE};
            --dtp-surface-soft: {SURFACE_SOFT};
            --dtp-surface-warm: {SURFACE_WARM};
            --dtp-border: {BORDER};
            --dtp-border-strong: {BORDER_STRONG};
            --dtp-text: {TEXT};
            --dtp-muted: {MUTED_TEXT};
            --dtp-navy: {NAVY};
            --dtp-blue: {BLUE};
            --dtp-blue-soft: {BLUE_SOFT};
            --dtp-green: {GREEN};
            --dtp-amber: {AMBER};
            --dtp-red: {RED};
            --dtp-shadow: {SHADOW};
            --dtp-shadow-soft: {SHADOW_SOFT};
            --dtp-radius: 8px;
            --dtp-radius-sm: 6px;
            --dtp-font: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI",
                "Noto Sans KR", "Apple SD Gothic Neo", Arial, sans-serif;
        }}

        html, body, [class*="css"] {{
            font-family: var(--dtp-font);
            color: var(--dtp-text);
        }}

        .stApp {{
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.72) 0%, rgba(245, 247, 251, 0) 220px),
                var(--dtp-bg);
            color: var(--dtp-text);
        }}

        header[data-testid="stHeader"] {{
            background: transparent;
            box-shadow: none;
        }}

        #MainMenu,
        footer,
        div[data-testid="stDecoration"],
        div[data-testid="stToolbar"] {{
            display: none;
        }}

        .block-container {{
            max-width: 1440px;
            padding-top: 1.35rem;
            padding-bottom: 3rem;
            padding-left: clamp(1rem, 2vw, 2.25rem);
            padding-right: clamp(1rem, 2vw, 2.25rem);
        }}

        .main .block-container > div:first-child {{
            padding-top: 0;
        }}

        h1, h2, h3, h4, h5, h6 {{
            color: var(--dtp-text);
            letter-spacing: 0;
        }}

        p, li, label, span {{
            letter-spacing: 0;
        }}

        a {{
            color: var(--dtp-blue);
            text-decoration: none;
        }}

        a:hover {{
            text-decoration: underline;
        }}

        [data-testid="stSidebar"] {{
            background:
                linear-gradient(180deg, rgba(31, 94, 255, 0.13) 0%, rgba(7, 23, 46, 0) 36%),
                var(--dtp-navy);
            border-right: 1px solid rgba(255, 255, 255, 0.08);
            box-shadow: 10px 0 28px rgba(7, 23, 46, 0.12);
        }}

        [data-testid="stSidebar"] > div {{
            padding-top: 1.25rem;
        }}

        [data-testid="stSidebar"] * {{
            color: #E7EEF9;
        }}

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {{
            color: #FFFFFF;
            font-weight: 800;
        }}

        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] li,
        [data-testid="stSidebar"] .stCaptionContainer {{
            color: #AAB8CF;
            font-size: 0.86rem;
            line-height: 1.55;
        }}

        [data-testid="stSidebar"] hr {{
            border-color: rgba(226, 232, 240, 0.14);
            margin: 1rem 0;
        }}

        [data-testid="stSidebar"] div[data-testid="stAlert"] {{
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: var(--dtp-radius);
        }}

        [data-testid="stSidebar"] a {{
            color: #DDE8FF;
            border-radius: var(--dtp-radius-sm);
        }}

        [data-testid="stSidebar"] a[aria-current="page"],
        [data-testid="stSidebar"] a:hover {{
            background: rgba(255, 255, 255, 0.1);
            text-decoration: none;
        }}

        .dtp-sidebar-brand {{
            border: 1px solid rgba(255, 255, 255, 0.13);
            border-radius: var(--dtp-radius);
            background: rgba(255, 255, 255, 0.07);
            padding: 0.9rem 0.95rem;
            margin-bottom: 1rem;
        }}

        .dtp-sidebar-kicker {{
            color: #93B4FF;
            font-size: 0.68rem;
            font-weight: 850;
            text-transform: uppercase;
            margin-bottom: 0.24rem;
        }}

        .dtp-sidebar-title {{
            color: #FFFFFF;
            font-size: 1.15rem;
            font-weight: 900;
            line-height: 1.2;
        }}

        .dtp-sidebar-caption {{
            color: #AAB8CF;
            font-size: 0.78rem;
            line-height: 1.45;
            margin-top: 0.22rem;
        }}

        .dtp-page-header {{
            position: relative;
            overflow: hidden;
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-top: 3px solid var(--dtp-blue);
            border-radius: var(--dtp-radius);
            padding: 1.25rem 1.35rem;
            margin: 0 0 1rem;
            box-shadow: var(--dtp-shadow-soft);
        }}

        .dtp-page-header::after {{
            content: "";
            position: absolute;
            inset: 0;
            pointer-events: none;
            background: linear-gradient(90deg, rgba(31, 94, 255, 0.045), rgba(255, 255, 255, 0));
        }}

        .dtp-page-eyebrow {{
            position: relative;
            z-index: 1;
            color: var(--dtp-blue);
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0;
            text-transform: uppercase;
            margin-bottom: 0.34rem;
        }}

        .dtp-page-title-row {{
            position: relative;
            z-index: 1;
            display: flex;
            align-items: flex-start;
            justify-content: space-between;
            gap: 1rem;
        }}

        .dtp-page-title {{
            color: var(--dtp-text);
            font-size: 1.78rem;
            font-weight: 850;
            line-height: 1.22;
            margin: 0;
        }}

        .dtp-page-icon {{
            color: #516078;
            font-size: 0.76rem;
            font-weight: 800;
            padding: 0.22rem 0.45rem;
            border: 1px solid var(--dtp-border);
            border-radius: var(--dtp-radius-sm);
            background: var(--dtp-surface-soft);
            white-space: nowrap;
        }}

        .dtp-page-subtitle {{
            position: relative;
            z-index: 1;
            color: var(--dtp-muted);
            font-size: 0.93rem;
            line-height: 1.6;
            margin: 0.55rem 0 0;
            max-width: 980px;
        }}

        .dtp-page-meta {{
            position: relative;
            z-index: 1;
            display: flex;
            flex-wrap: wrap;
            gap: 0.4rem;
            margin-top: 0.8rem;
        }}

        .dtp-mock-notice {{
            display: grid;
            grid-template-columns: auto 1fr;
            gap: 0.7rem;
            align-items: start;
            background: #FFFBEB;
            border: 1px solid #F3D897;
            border-left: 4px solid var(--dtp-amber);
            border-radius: var(--dtp-radius);
            padding: 0.85rem 1rem;
            margin: 0.75rem 0 1.05rem;
            box-shadow: var(--dtp-shadow-soft);
        }}

        .dtp-mock-notice-mark {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 1.65rem;
            height: 1.65rem;
            border-radius: var(--dtp-radius-sm);
            color: #854D0E;
            background: #FEF3C7;
            border: 1px solid #FDE68A;
            font-weight: 900;
        }}

        .dtp-mock-notice-title {{
            color: #713F12;
            font-size: 0.88rem;
            font-weight: 850;
            margin-bottom: 0.14rem;
        }}

        .dtp-mock-notice-body {{
            color: #854D0E;
            font-size: 0.84rem;
            line-height: 1.55;
        }}

        .dtp-section-title {{
            display: grid;
            grid-template-columns: 4px 1fr;
            gap: 0.65rem;
            align-items: start;
            margin-top: 1.35rem;
            margin-bottom: 0.72rem;
        }}

        .dtp-section-title::before {{
            content: "";
            width: 4px;
            height: 1.15rem;
            margin-top: 0.16rem;
            border-radius: 3px;
            background: var(--dtp-blue);
        }}

        .dtp-section-title h2 {{
            color: var(--dtp-text);
            font-size: 1.02rem;
            font-weight: 850;
            line-height: 1.35;
            margin: 0;
        }}

        .dtp-section-title p {{
            color: var(--dtp-muted);
            font-size: 0.84rem;
            line-height: 1.55;
            margin: 0.22rem 0 0;
        }}

        .dtp-table-caption {{
            color: var(--dtp-muted);
            font-size: 0.8rem;
            line-height: 1.5;
            margin: -0.15rem 0 0.55rem;
        }}

        .dtp-feature-card,
        .dtp-stage-card,
        .dtp-detail-item {{
            height: 100%;
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-top: 3px solid var(--dtp-blue);
            border-radius: var(--dtp-radius);
            box-shadow: var(--dtp-shadow-soft);
            padding: 0.88rem 0.95rem;
            margin-bottom: 0.55rem;
        }}

        .dtp-feature-card.success,
        .dtp-stage-card.success {{
            border-top-color: var(--dtp-green);
        }}

        .dtp-feature-card.warning,
        .dtp-stage-card.warning {{
            border-top-color: var(--dtp-amber);
            background: linear-gradient(180deg, rgba(183, 121, 31, 0.055), rgba(255, 255, 255, 0) 52%);
        }}

        .dtp-feature-card.danger,
        .dtp-stage-card.danger {{
            border-top-color: var(--dtp-red);
            background: linear-gradient(180deg, rgba(194, 65, 58, 0.052), rgba(255, 255, 255, 0) 52%);
        }}

        .dtp-feature-card.evidence,
        .dtp-feature-card.report,
        .dtp-stage-card.evidence,
        .dtp-stage-card.report {{
            border-top-color: #D69E2E;
            background: var(--dtp-surface-warm);
        }}

        .dtp-card-meta,
        .dtp-stage-index,
        .dtp-detail-label {{
            color: var(--dtp-muted);
            font-size: 0.7rem;
            font-weight: 850;
            text-transform: uppercase;
            margin-bottom: 0.34rem;
        }}

        .dtp-feature-title,
        .dtp-stage-title {{
            color: var(--dtp-text);
            font-size: 0.95rem;
            font-weight: 850;
            line-height: 1.35;
            margin-bottom: 0.28rem;
        }}

        .dtp-feature-body,
        .dtp-stage-body,
        .dtp-detail-value {{
            color: var(--dtp-muted);
            font-size: 0.82rem;
            line-height: 1.55;
        }}

        .dtp-stage-card {{
            position: relative;
            min-height: 128px;
        }}

        .dtp-stage-index {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            min-width: 2rem;
            height: 1.35rem;
            border-radius: var(--dtp-radius-sm);
            color: #2452B8;
            background: var(--dtp-blue-soft);
            border: 1px solid #C9D8FF;
        }}

        .dtp-detail-item {{
            border-top: 1px solid var(--dtp-border);
            padding: 0.78rem 0.85rem;
        }}

        .dtp-detail-value {{
            color: var(--dtp-text);
            font-weight: 680;
        }}

        .dtp-kpi-card {{
            min-height: 112px;
            height: 100%;
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-top: 3px solid var(--dtp-blue);
            border-radius: var(--dtp-radius);
            padding: 0.9rem 0.95rem;
            box-shadow: var(--dtp-shadow-soft);
        }}

        .dtp-kpi-card.neutral {{
            border-top-color: var(--dtp-blue);
        }}

        .dtp-kpi-card.success {{
            border-top-color: var(--dtp-green);
        }}

        .dtp-kpi-card.warning {{
            border-top-color: var(--dtp-amber);
        }}

        .dtp-kpi-card.danger {{
            border-top-color: var(--dtp-red);
        }}

        .dtp-kpi-label {{
            color: var(--dtp-muted);
            font-size: 0.74rem;
            font-weight: 780;
            letter-spacing: 0;
            margin-bottom: 0.36rem;
            line-height: 1.35;
        }}

        .dtp-kpi-value {{
            color: var(--dtp-text);
            font-size: 1.66rem;
            line-height: 1.16;
            font-weight: 850;
        }}

        .dtp-kpi-helper {{
            color: var(--dtp-muted);
            font-size: 0.76rem;
            line-height: 1.45;
            margin-top: 0.4rem;
        }}

        .dtp-badge {{
            display: inline-flex;
            align-items: center;
            border-radius: var(--dtp-radius-sm);
            border: 1px solid var(--dtp-border);
            padding: 0.16rem 0.5rem;
            margin: 0.08rem 0.2rem 0.08rem 0;
            font-size: 0.72rem;
            font-weight: 800;
            line-height: 1.28;
            white-space: nowrap;
            vertical-align: middle;
        }}

        .dtp-badge-neutral {{
            color: #2452B8;
            background: var(--dtp-blue-soft);
            border-color: #C9D8FF;
        }}

        .dtp-badge-success {{
            color: #166534;
            background: #EAF8F0;
            border-color: #BFE7CF;
        }}

        .dtp-badge-warning {{
            color: #854D0E;
            background: #FFF7DF;
            border-color: #F4D28C;
        }}

        .dtp-badge-danger {{
            color: #9F1D1D;
            background: #FFF0F0;
            border-color: #F0B9B9;
        }}

        .dtp-badge-muted {{
            color: #475569;
            background: #F1F5F9;
            border-color: var(--dtp-border);
        }}

        .dtp-info-panel {{
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-left: 4px solid var(--dtp-blue);
            border-radius: var(--dtp-radius);
            padding: 0.88rem 1rem;
            margin: 0.72rem 0 1rem;
            box-shadow: var(--dtp-shadow-soft);
        }}

        .dtp-info-panel.info,
        .dtp-info-panel.neutral {{
            border-left-color: var(--dtp-blue);
        }}

        .dtp-info-panel.success {{
            border-left-color: var(--dtp-green);
            background: linear-gradient(90deg, rgba(22, 132, 90, 0.045), rgba(255, 255, 255, 0));
        }}

        .dtp-info-panel.warning {{
            border-left-color: var(--dtp-amber);
            background: linear-gradient(90deg, rgba(183, 121, 31, 0.07), rgba(255, 255, 255, 0));
        }}

        .dtp-info-panel.danger {{
            border-left-color: var(--dtp-red);
            background: linear-gradient(90deg, rgba(194, 65, 58, 0.065), rgba(255, 255, 255, 0));
        }}

        .dtp-info-panel.evidence,
        .dtp-info-panel.report,
        .dtp-info-panel.warm {{
            border-left-color: #D69E2E;
            background: var(--dtp-surface-warm);
        }}

        .dtp-info-title {{
            color: var(--dtp-text);
            font-size: 0.88rem;
            font-weight: 850;
            line-height: 1.35;
            margin-bottom: 0.25rem;
        }}

        .dtp-info-body {{
            color: var(--dtp-muted);
            font-size: 0.83rem;
            line-height: 1.58;
        }}

        .dtp-info-body code,
        .dtp-footer-note code {{
            color: #1E3A8A;
            background: var(--dtp-blue-soft);
            border: 1px solid #C9D8FF;
            border-radius: 4px;
            padding: 0.06rem 0.28rem;
        }}

        .dtp-footer-note {{
            color: var(--dtp-muted);
            background: rgba(255, 255, 255, 0.55);
            border-top: 1px solid var(--dtp-border);
            padding-top: 0.85rem;
            margin-top: 1.5rem;
            font-size: 0.84rem;
            line-height: 1.58;
        }}

        div[data-testid="stMetric"] {{
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-top: 3px solid var(--dtp-blue);
            border-radius: var(--dtp-radius);
            padding: 0.82rem 0.9rem;
            box-shadow: var(--dtp-shadow-soft);
        }}

        div[data-testid="stMetric"] label {{
            color: var(--dtp-muted);
            font-weight: 750;
        }}

        div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
            color: var(--dtp-text);
            font-weight: 850;
        }}

        div[data-testid="stDataFrame"] {{
            border: 1px solid var(--dtp-border);
            border-radius: var(--dtp-radius);
            overflow: hidden;
            background: var(--dtp-surface);
            box-shadow: var(--dtp-shadow-soft);
        }}

        div[data-testid="stDataFrame"] [role="grid"],
        div[data-testid="stDataFrame"] canvas {{
            font-family: var(--dtp-font);
        }}

        .stDataFrame,
        .stTable {{
            font-size: 0.84rem;
        }}

        [data-testid="stTable"] {{
            border: 1px solid var(--dtp-border);
            border-radius: var(--dtp-radius);
            overflow: hidden;
            background: var(--dtp-surface);
        }}

        [data-testid="stHorizontalBlock"] {{
            gap: 1rem;
        }}

        div[data-testid="stTabs"] {{
            border-bottom: 0;
        }}

        div[data-testid="stTabs"] button {{
            color: var(--dtp-muted);
            font-size: 0.86rem;
            font-weight: 760;
            border-radius: var(--dtp-radius-sm) var(--dtp-radius-sm) 0 0;
        }}

        div[data-testid="stTabs"] button[aria-selected="true"] {{
            color: var(--dtp-blue);
            background: rgba(31, 94, 255, 0.06);
            border-bottom: 2px solid var(--dtp-blue);
        }}

        div[data-testid="stTabs"] [data-baseweb="tab-panel"] {{
            padding-top: 0.9rem;
        }}

        div[data-testid="stSelectbox"] label,
        div[data-testid="stMultiSelect"] label,
        div[data-testid="stTextInput"] label,
        div[data-testid="stTextArea"] label,
        div[data-testid="stDateInput"] label {{
            color: var(--dtp-text);
            font-size: 0.82rem;
            font-weight: 780;
        }}

        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] textarea,
        textarea {{
            background: var(--dtp-surface);
            border-color: var(--dtp-border);
            border-radius: var(--dtp-radius-sm);
            box-shadow: none;
        }}

        div[data-baseweb="select"] > div:hover,
        div[data-baseweb="input"] > div:hover,
        textarea:hover {{
            border-color: var(--dtp-border-strong);
        }}

        div[data-baseweb="select"] > div:focus-within,
        div[data-baseweb="input"] > div:focus-within,
        textarea:focus {{
            border-color: var(--dtp-blue);
            box-shadow: 0 0 0 2px rgba(31, 94, 255, 0.13);
        }}

        div[data-baseweb="tag"],
        span[data-baseweb="tag"] {{
            background: var(--dtp-blue-soft);
            border: 1px solid #C9D8FF;
            border-radius: var(--dtp-radius-sm);
            color: #2452B8;
        }}

        div[data-baseweb="tag"] span,
        span[data-baseweb="tag"] span {{
            color: #2452B8;
            font-weight: 720;
        }}

        div[data-baseweb="tag"] svg,
        span[data-baseweb="tag"] svg {{
            color: #2452B8;
            fill: #2452B8;
        }}

        div.stButton > button,
        div.stDownloadButton > button,
        button[kind="primary"],
        button[kind="secondary"] {{
            min-height: 2.35rem;
            border-radius: var(--dtp-radius-sm);
            border: 1px solid var(--dtp-border-strong);
            background: var(--dtp-surface);
            color: var(--dtp-text);
            font-weight: 800;
            letter-spacing: 0;
            box-shadow: var(--dtp-shadow-soft);
        }}

        div.stButton > button:hover,
        div.stDownloadButton > button:hover,
        button[kind="primary"]:hover,
        button[kind="secondary"]:hover {{
            border-color: var(--dtp-blue);
            color: var(--dtp-blue);
            background: #F8FBFF;
        }}

        div.stButton > button:focus,
        div.stDownloadButton > button:focus {{
            box-shadow: 0 0 0 2px rgba(31, 94, 255, 0.13);
        }}

        div.stForm {{
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-radius: var(--dtp-radius);
            padding: 0.9rem 1rem;
            box-shadow: var(--dtp-shadow-soft);
        }}

        div[data-testid="stVerticalBlockBorderWrapper"] {{
            border-color: var(--dtp-border);
            border-radius: var(--dtp-radius);
            background: rgba(255, 255, 255, 0.78);
            box-shadow: var(--dtp-shadow-soft);
        }}

        details[data-testid="stExpander"] {{
            background: var(--dtp-surface);
            border: 1px solid var(--dtp-border);
            border-radius: var(--dtp-radius);
            box-shadow: var(--dtp-shadow-soft);
        }}

        details[data-testid="stExpander"] summary {{
            color: var(--dtp-text);
            font-weight: 780;
        }}

        div[data-testid="stAlert"] {{
            border-radius: var(--dtp-radius);
            border: 1px solid var(--dtp-border);
            box-shadow: var(--dtp-shadow-soft);
        }}

        div[data-testid="stCaptionContainer"] {{
            color: var(--dtp-muted);
            font-size: 0.82rem;
            line-height: 1.52;
        }}

        div[data-testid="stJson"] {{
            border: 1px solid var(--dtp-border);
            border-radius: var(--dtp-radius);
            background: var(--dtp-surface);
        }}

        pre {{
            background: #0B1220;
            color: #E5EEF9;
            border-radius: var(--dtp-radius);
            border: 1px solid #1E293B;
            padding: 0.9rem 1rem;
        }}

        @media (max-width: 768px) {{
            .block-container {{
                padding-left: 0.85rem;
                padding-right: 0.85rem;
            }}

            .dtp-page-title-row {{
                display: block;
            }}

            .dtp-page-icon {{
                display: inline-flex;
                margin-top: 0.65rem;
            }}

            .dtp-page-title {{
                font-size: 1.45rem;
            }}

            .dtp-kpi-card {{
                min-height: auto;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
