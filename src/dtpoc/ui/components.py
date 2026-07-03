"""Small shared Streamlit UI components."""

from __future__ import annotations

from collections.abc import Mapping
from html import escape
from typing import Any

from dtpoc.config import MOCK_DATA_WARNING

_BADGE_TONE_CLASS = {
    "neutral": "dtp-badge-neutral",
    "info": "dtp-badge-neutral",
    "success": "dtp-badge-success",
    "warning": "dtp-badge-warning",
    "danger": "dtp-badge-danger",
}

_STATUS_TONES = {
    "NORMAL": "success",
    "ACTION_COMPLETED": "success",
    "COMPLETED": "success",
    "APPROVED": "success",
    "POST_REVIEW_COMPLETED": "success",
    "EXPORT_ALLOWED": "success",
    "COVERED": "success",
    "LOW": "success",
    "REQUESTED": "neutral",
    "UNDER_REVIEW": "neutral",
    "CONCEPT_COVERED": "neutral",
    "PENDING": "warning",
    "POST_CHECK_REQUIRED": "warning",
    "REVIEW_REQUIRED": "warning",
    "ACTION_IN_PROGRESS": "warning",
    "ADDITIONAL_REVIEW": "warning",
    "FUTURE_EXTENSION": "warning",
    "MEDIUM": "warning",
    "RISK": "danger",
    "REJECTED": "danger",
    "EXPORT_DENIED": "danger",
    "OVERDUE": "danger",
    "LOST_REPORTED": "danger",
    "HIGH": "danger",
    "CRITICAL": "danger",
}

_RISK_TONES = {
    "LOW": "success",
    "MEDIUM": "warning",
    "HIGH": "danger",
    "CRITICAL": "danger",
}


def _badge_class(tone: str) -> str:
    return _BADGE_TONE_CLASS.get(tone, _BADGE_TONE_CLASS["neutral"])


def _badge_html(value: object, tone: str = "neutral") -> str:
    text = escape(str(value if value is not None else ""))
    return f'<span class="dtp-badge {_badge_class(tone)}">{text}</span>'


def format_label(value: object, mapping: Mapping[str, str] | None = None) -> str:
    """Return a display label from a mapping, falling back to the raw value."""
    text = "" if value is None else str(value)
    if not mapping:
        return text
    return mapping.get(text, text)


def render_mock_data_notice() -> None:
    """Render the required Mock data notice as a visible warning panel."""
    render_info_panel("Mock data only", MOCK_DATA_WARNING, tone="warning")


def render_page_header(title: str, subtitle: str | None = None, icon: str | None = None) -> None:
    """Render a consistent page header for portfolio pages."""
    import streamlit as st

    icon_text = f"{escape(icon)} " if icon else ""
    subtitle_html = f'<p class="dtp-page-subtitle">{escape(subtitle)}</p>' if subtitle else ""
    st.markdown(
        f"""
        <div class="dtp-page-header">
            <div class="dtp-page-eyebrow">Defense-Tech Protection Ops Center</div>
            <h1 class="dtp-page-title">{icon_text}{escape(title)}</h1>
            {subtitle_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_title(title: str, description: str | None = None) -> None:
    """Render a compact section heading with optional explanatory text."""
    import streamlit as st

    description_html = f"<p>{escape(description)}</p>" if description else ""
    st.markdown(
        f"""
        <div class="dtp-section-title">
            <h2>{escape(title)}</h2>
            {description_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(
    label: str,
    value: object,
    helper: str | None = None,
    tone: str = "neutral",
) -> None:
    """Render one KPI card using controlled, escaped HTML."""
    import streamlit as st

    safe_tone = tone if tone in {"neutral", "success", "warning", "danger"} else "neutral"
    helper_html = f'<div class="dtp-kpi-helper">{escape(helper)}</div>' if helper else ""
    st.markdown(
        f"""
        <div class="dtp-kpi-card {safe_tone}">
            <div class="dtp-kpi-label">{escape(label)}</div>
            <div class="dtp-kpi-value">{escape(str(value))}</div>
            {helper_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_grid(items: list[Mapping[str, Any]]) -> None:
    """Render KPI cards in responsive Streamlit column rows."""
    import streamlit as st

    if not items:
        return

    for row_start in range(0, len(items), 4):
        row_items = items[row_start : row_start + 4]
        columns = st.columns(len(row_items))
        for column, item in zip(columns, row_items, strict=False):
            with column:
                render_kpi_card(
                    label=str(item.get("label", "")),
                    value=item.get("value", ""),
                    helper=item.get("helper"),
                    tone=str(item.get("tone", "neutral")),
                )


def render_status_badge(value: object) -> str:
    """Return safe HTML for a status badge."""
    key = str(value or "").strip()
    return _badge_html(key, _STATUS_TONES.get(key, "neutral"))


def render_risk_badge(value: object) -> str:
    """Return safe HTML for a risk badge."""
    key = str(value or "").strip().upper()
    return _badge_html(key, _RISK_TONES.get(key, "neutral"))


def render_info_panel(title: str, body: str, tone: str = "info") -> None:
    """Render an audit-style information panel."""
    import streamlit as st

    safe_tone = tone if tone in {"info", "success", "warning", "danger"} else "info"
    st.markdown(
        f"""
        <div class="dtp-info-panel {safe_tone}">
            <div class="dtp-info-title">{escape(title)}</div>
            <div class="dtp-info-body">{escape(body)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_footer_note(text: str) -> None:
    """Render a subdued footer note for interview explanation context."""
    import streamlit as st

    st.markdown(
        f'<div class="dtp-footer-note">{escape(text)}</div>',
        unsafe_allow_html=True,
    )
