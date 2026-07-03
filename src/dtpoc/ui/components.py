"""Small shared Streamlit UI components."""

from __future__ import annotations

from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from html import escape
from typing import Any

from dtpoc.config import MOCK_DATA_WARNING

_NAV_ITEMS = [
    ("Home / 프로젝트 개요", "app.py", "포트폴리오 목적과 실행 범위"),
    ("Security Ops Dashboard", "pages/1_dashboard.py", "운영 지표와 확인 필요 항목"),
    ("저장매체 관리", "pages/2_media_inventory.py", "발급, 회수, 미회수 추적"),
    ("자료반출 승인", "pages/3_export_approval.py", "신청, 승인번호, 사후점검"),
    ("DLP/DRM 로그 점검", "pages/4_log_review.py", "Mock 로그 규칙 점검"),
    ("월별 보안점검 보고", "pages/5_monthly_report.py", "Markdown 보고서 생성"),
    ("노트북/보안매체 반출", "pages/6_laptop_export_check.py", "반출 전후 점검"),
    ("통제·증빙 매트릭스", "pages/7_control_evidence_matrix.py", "점검항목과 증빙 연결"),
]

_TONE_CLASSES = {
    "neutral": "dtp-badge-neutral",
    "info": "dtp-badge-neutral",
    "success": "dtp-badge-success",
    "warning": "dtp-badge-warning",
    "danger": "dtp-badge-danger",
    "muted": "dtp-badge-muted",
}

_PANEL_TONES = {"info", "neutral", "success", "warning", "danger", "evidence", "report", "warm"}

_KPI_TONES = {"neutral", "success", "warning", "danger"}

_STATUS_TONES = {
    "ACTION_COMPLETED": "success",
    "APPROVED": "success",
    "COMPLETED": "success",
    "COVERED": "success",
    "EXPORT_ALLOWED": "success",
    "IN_STORAGE": "success",
    "LOW": "success",
    "NORMAL": "success",
    "POST_REVIEW_COMPLETED": "success",
    "RETURNED": "success",
    "ADDITIONAL_REVIEW": "warning",
    "ACTION_IN_PROGRESS": "warning",
    "CONCEPT_COVERED": "warning",
    "EXPORTED": "warning",
    "FUTURE_EXTENSION": "warning",
    "ISSUED": "warning",
    "MEDIUM": "warning",
    "PENDING": "warning",
    "POST_CHECK_REQUIRED": "warning",
    "REQUESTED": "warning",
    "REVIEW_REQUIRED": "warning",
    "UNDER_REVIEW": "warning",
    "CRITICAL": "danger",
    "ERROR": "danger",
    "EXPORT_DENIED": "danger",
    "HIGH": "danger",
    "LOST_REPORTED": "danger",
    "OVERDUE": "danger",
    "REJECTED": "danger",
    "RISK": "danger",
    "DISPOSED": "muted",
    "NOT_APPLICABLE": "muted",
    "NOT_REQUIRED": "muted",
}

_RISK_TONES = {
    "LOW": "success",
    "MEDIUM": "warning",
    "HIGH": "danger",
    "CRITICAL": "danger",
}


def _html(value: object) -> str:
    return escape("" if value is None else str(value))


def _html_lines(value: object) -> str:
    return _html(value).replace("\n", "<br>")


def _tone_class(tone: str) -> str:
    return _TONE_CLASSES.get(tone, _TONE_CLASSES["neutral"])


def _normalise_code(value: object) -> str:
    return str(value or "").strip()


def _badge_html(value: object, tone: str = "neutral") -> str:
    text = _html(value)
    return f'<span class="dtp-badge {_tone_class(tone)}">{text}</span>'


def _meta_html(meta: Sequence[str] | None) -> str:
    if not meta:
        return ""

    badges = "".join(_badge_html(item, "muted") for item in meta if str(item).strip())
    if not badges:
        return ""
    return f'<div class="dtp-page-meta">{badges}</div>'


def _card_tone(tone: str | None) -> str:
    if tone in {"neutral", "info", "success", "warning", "danger", "evidence", "report"}:
        return tone
    return "neutral"


def format_label(value: object, mapping: Mapping[str, str] | None = None) -> str:
    """Return a display label from a mapping, falling back to the raw value."""
    text = "" if value is None else str(value)
    if not mapping:
        return text
    return mapping.get(text, text)


def render_sidebar_nav() -> None:
    """Render a Korean-first sidebar navigation for the multipage app."""
    import streamlit as st

    st.sidebar.markdown(
        """
        <div class="dtp-sidebar-brand">
            <div class="dtp-sidebar-kicker">Portfolio Console</div>
            <div class="dtp-sidebar-title">DTPOC</div>
            <div class="dtp-sidebar-caption">Defense-Tech Protection Ops Center</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.markdown("### 화면 이동")
    for label, page, caption in _NAV_ITEMS:
        try:
            st.sidebar.page_link(page, label=label)
        except Exception as exc:
            if exc.__class__.__name__ != "StreamlitPageNotFoundError":
                raise
            st.sidebar.markdown(f"**{_html(label)}**")
        st.sidebar.caption(caption)
    st.sidebar.markdown("---")
    st.sidebar.info("모든 화면은 실제 회사 데이터가 아닌 Mock CSV 기반 포트폴리오 시연입니다.")


def render_mock_data_notice() -> None:
    """Render the required Mock data notice as a visible warning panel."""
    import streamlit as st

    st.markdown(
        f"""
        <div class="dtp-mock-notice">
            <div class="dtp-mock-notice-mark">M</div>
            <div>
                <div class="dtp-mock-notice-title">Mock data only</div>
                <div class="dtp-mock-notice-body">{_html_lines(MOCK_DATA_WARNING)}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(
    title: str,
    subtitle: str | None = None,
    icon: str | None = None,
    meta: Sequence[str] | None = None,
) -> None:
    """Render a consistent page header for portfolio pages."""
    import streamlit as st

    icon_html = f'<span class="dtp-page-icon">{_html(icon)}</span>' if icon else ""
    subtitle_html = f'<p class="dtp-page-subtitle">{_html_lines(subtitle)}</p>' if subtitle else ""
    st.markdown(
        f"""
        <div class="dtp-page-header">
            <div class="dtp-page-eyebrow">Defense-Tech Protection Ops Center</div>
            <div class="dtp-page-title-row">
                <h1 class="dtp-page-title">{_html(title)}</h1>
                {icon_html}
            </div>
            {subtitle_html}
            {_meta_html(meta)}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card_grid(cards: Sequence[Mapping[str, object]], columns: int = 3) -> None:
    """Render compact enterprise cards in Streamlit columns."""
    import streamlit as st

    if not cards:
        return

    columns = max(1, min(columns, 4))
    for row_start in range(0, len(cards), columns):
        row_cards = cards[row_start : row_start + columns]
        st_columns = st.columns(len(row_cards))
        for column, card in zip(st_columns, row_cards, strict=False):
            tone = _card_tone(str(card.get("tone", "neutral")))
            meta = card.get("meta")
            meta_html = f'<div class="dtp-card-meta">{_html(meta)}</div>' if meta else ""
            with column:
                st.markdown(
                    f"""
                    <div class="dtp-feature-card {tone}">
                        {meta_html}
                        <div class="dtp-feature-title">{_html(card.get("title", ""))}</div>
                        <div class="dtp-feature-body">{_html_lines(card.get("body", ""))}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def render_workflow_steps(steps: Sequence[Mapping[str, object]], columns: int = 4) -> None:
    """Render process steps without implying real production integration."""
    import streamlit as st

    if not steps:
        return

    columns = max(1, min(columns, 4))
    for row_start in range(0, len(steps), columns):
        row_steps = steps[row_start : row_start + columns]
        st_columns = st.columns(len(row_steps))
        for index, (column, step) in enumerate(
            zip(st_columns, row_steps, strict=False),
            start=row_start + 1,
        ):
            tone = _card_tone(str(step.get("tone", "neutral")))
            with column:
                st.markdown(
                    f"""
                    <div class="dtp-stage-card {tone}">
                        <div class="dtp-stage-index">{index:02d}</div>
                        <div class="dtp-stage-title">{_html(step.get("title", ""))}</div>
                        <div class="dtp-stage-body">{_html_lines(step.get("body", ""))}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def render_detail_grid(items: Sequence[tuple[str, object]], columns: int = 2) -> None:
    """Render label/value detail rows as audit evidence cards."""
    import streamlit as st

    if not items:
        return

    columns = max(1, min(columns, 3))
    for row_start in range(0, len(items), columns):
        row_items = items[row_start : row_start + columns]
        st_columns = st.columns(len(row_items))
        for column, (label, value) in zip(st_columns, row_items, strict=False):
            with column:
                st.markdown(
                    f"""
                    <div class="dtp-detail-item">
                        <div class="dtp-detail-label">{_html(label)}</div>
                        <div class="dtp-detail-value">{_html_lines(value)}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def render_section_title(
    title: str,
    description: str | None = None,
    eyebrow: str | None = None,
) -> None:
    """Render a compact section heading with optional explanatory text."""
    import streamlit as st

    eyebrow_text = f"{_html(eyebrow)} / " if eyebrow else ""
    description_html = f"<p>{_html_lines(description)}</p>" if description else ""
    st.markdown(
        f"""
        <div class="dtp-section-title">
            <div>
                <h2>{eyebrow_text}{_html(title)}</h2>
                {description_html}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_table_caption(title: str, description: str | None = None) -> None:
    """Render a small caption before dense tables."""
    import streamlit as st

    body = f"{_html(title)}"
    if description:
        body = f"{body}<br>{_html_lines(description)}"
    st.markdown(f'<div class="dtp-table-caption">{body}</div>', unsafe_allow_html=True)


@contextmanager
def filter_panel(title: str, description: str | None = None) -> Iterator[None]:
    """Wrap page filters in a consistent native Streamlit bordered panel."""
    import streamlit as st

    render_section_title(title, description)
    with st.container(border=True):
        yield


def render_kpi_card(
    label: str,
    value: object,
    helper: str | None = None,
    tone: str = "neutral",
    status: str | None = None,
) -> None:
    """Render one KPI card using controlled, escaped HTML."""
    import streamlit as st

    selected_tone = status or tone
    safe_tone = selected_tone if selected_tone in _KPI_TONES else "neutral"
    helper_html = f'<div class="dtp-kpi-helper">{_html_lines(helper)}</div>' if helper else ""
    st.markdown(
        f"""
        <div class="dtp-kpi-card {safe_tone}">
            <div class="dtp-kpi-label">{_html(label)}</div>
            <div class="dtp-kpi-value">{_html(value)}</div>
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
                    status=item.get("status"),
                )


def render_badge(value: object, tone: str = "neutral") -> str:
    """Return safe HTML for a general badge."""
    return _badge_html(value, tone)


def render_status_badge(value: object) -> str:
    """Return safe HTML for a status badge."""
    key = _normalise_code(value)
    return _badge_html(key, _STATUS_TONES.get(key.upper(), "neutral"))


def render_risk_badge(value: object) -> str:
    """Return safe HTML for a risk badge."""
    key = _normalise_code(value).upper()
    return _badge_html(key, _RISK_TONES.get(key, "neutral"))


def render_info_panel(title: str, body: str, tone: str = "info") -> None:
    """Render an audit-style information panel."""
    import streamlit as st

    safe_tone = tone if tone in _PANEL_TONES else "info"
    st.markdown(
        f"""
        <div class="dtp-info-panel {safe_tone}">
            <div class="dtp-info-title">{_html(title)}</div>
            <div class="dtp-info-body">{_html_lines(body)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_evidence_panel(title: str, body: str) -> None:
    """Render a warm evidence/context panel for audit pages."""
    render_info_panel(title, body, tone="evidence")


def render_report_panel(title: str, body: str) -> None:
    """Render a warm report/context panel for report pages."""
    render_info_panel(title, body, tone="report")


def render_action_note(title: str, body: str, tone: str = "warning") -> None:
    """Render a compact action note for review queues."""
    render_info_panel(title, body, tone=tone)


def render_page_footer_note(text: str) -> None:
    """Render a subdued footer note for interview explanation context."""
    import streamlit as st

    st.markdown(
        f'<div class="dtp-footer-note">{_html_lines(text)}</div>',
        unsafe_allow_html=True,
    )
