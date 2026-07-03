"""
1_dashboard.py

Defense-Tech Protection Ops Center
대시보드 페이지

목적:
- 저장매체, 자료반출, DLP/DRM Mock 로그의 월별 보안운영 현황을 한 화면에 요약한다.
- 확인필요 이벤트와 조치대상 항목을 빠르게 파악할 수 있게 한다.

주의:
- 실제 회사 데이터, 실제 방산자료, 실제 보안로그를 사용하지 않는다.
- 모든 데이터는 data/ 폴더의 Mock CSV를 기준으로 한다.
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dtpoc.config import APP_TITLE
from dtpoc.data.loader import (
    load_dlp_logs,
    load_drm_logs,
    load_export_requests,
    load_media_inventory,
)
from dtpoc.domain.metrics import count_in as count_values
from dtpoc.domain.metrics import safe_count
from dtpoc.ui.components import (
    render_card_grid,
    render_info_panel,
    render_kpi_grid,
    render_mock_data_notice,
    render_page_footer_note,
    render_page_header,
    render_section_title,
    render_sidebar_nav,
    render_table_caption,
)
from dtpoc.ui.styles import inject_global_css

PAGE_TITLE = "대시보드"


def configure_page() -> None:
    st.set_page_config(
        page_title=f"{APP_TITLE} - {PAGE_TITLE}",
        page_icon="🛡️",
        layout="wide",
    )


def status_counts(df: pd.DataFrame, column: str) -> pd.DataFrame:
    if df.empty or column not in df.columns:
        return pd.DataFrame(columns=["구분", "건수"])

    counts = (
        df[column].fillna("UNKNOWN").astype(str).replace({"": "BLANK"}).value_counts().reset_index()
    )
    counts.columns = ["구분", "건수"]
    return counts


def render_header() -> None:
    render_page_header(
        "방산기술보호 운영 대시보드",
        "저장매체, 자료반출 승인, DLP/DRM Mock 로그, 월별 점검 흐름을 한 화면에서 확인합니다.",
        icon="SEC",
        meta=["운영 현황", "확인 필요 항목", "Mock CSV"],
    )
    render_mock_data_notice()
    return

    st.title("🛡️ 방산기술보호 운영 대시보드")
    st.caption("저장매체 · 자료반출 · DLP/DRM Mock 로그 · 월별 점검 현황")

    st.warning(
        "본 화면은 포트폴리오 목적의 Mock 대시보드입니다. "
        "실제 회사 내부정보, 실제 방산자료, 실제 보안로그를 사용하지 않습니다."
    )


def render_data_status(
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
) -> None:
    render_section_title(
        "1. Mock 데이터 로드 상태",
        "현재 대시보드가 사용하는 Mock CSV 파일의 로드 상태입니다.",
    )

    status_rows = [
        {
            "데이터": "저장매체 관리대장",
            "파일": "mock_media_inventory.csv",
            "건수": safe_count(media_df),
            "상태": "정상" if not media_df.empty else "없음",
        },
        {
            "데이터": "자료반출 승인대장",
            "파일": "mock_export_requests.csv",
            "건수": safe_count(export_df),
            "상태": "정상" if not export_df.empty else "없음",
        },
        {
            "데이터": "DLP Mock 로그",
            "파일": "mock_dlp_logs.csv",
            "건수": safe_count(dlp_df),
            "상태": "정상" if not dlp_df.empty else "없음",
        },
        {
            "데이터": "DRM Mock 로그",
            "파일": "mock_drm_logs.csv",
            "건수": safe_count(drm_df),
            "상태": "정상" if not drm_df.empty else "없음",
        },
    ]

    render_table_caption("Data source health", "대시보드가 참조하는 Mock CSV 로드 상태입니다.")
    st.dataframe(pd.DataFrame(status_rows), width="stretch", hide_index=True)
    return

    st.markdown("## 1. 데이터 로드 상태")

    status_rows = [
        {
            "데이터": "저장매체 관리대장",
            "파일": "mock_media_inventory.csv",
            "건수": safe_count(media_df),
            "상태": "정상" if not media_df.empty else "없음",
        },
        {
            "데이터": "자료반출 승인대장",
            "파일": "mock_export_requests.csv",
            "건수": safe_count(export_df),
            "상태": "정상" if not export_df.empty else "없음",
        },
        {
            "데이터": "DLP Mock 로그",
            "파일": "mock_dlp_logs.csv",
            "건수": safe_count(dlp_df),
            "상태": "정상" if not dlp_df.empty else "없음",
        },
        {
            "데이터": "DRM Mock 로그",
            "파일": "mock_drm_logs.csv",
            "건수": safe_count(drm_df),
            "상태": "정상" if not drm_df.empty else "없음",
        },
    ]

    st.dataframe(pd.DataFrame(status_rows), width="stretch", hide_index=True)


def render_top_metrics(
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
) -> None:
    render_section_title(
        "2. 월별 보안운영 핵심 지표",
        "면접에서 가장 먼저 설명할 수 있는 저장매체, 자료반출, DLP/DRM 점검 요약입니다.",
    )

    media_total = safe_count(media_df)
    media_issued = count_values(media_df, "media_status", ["ISSUED"])
    media_overdue = count_values(media_df, "media_status", ["OVERDUE"])
    media_lost = count_values(media_df, "media_status", ["LOST_REPORTED"])

    export_total = safe_count(export_df)
    export_pending = count_values(export_df, "approval_status", ["REQUESTED", "UNDER_REVIEW"])
    export_approved = count_values(export_df, "approval_status", ["APPROVED"])
    export_rejected = count_values(export_df, "approval_status", ["REJECTED"])
    export_post_pending = count_values(export_df, "post_review_status", ["PENDING"])

    dlp_total = safe_count(dlp_df)
    dlp_review = count_values(dlp_df, "status", ["REVIEW_REQUIRED", "RISK"])
    drm_missing_approval = (
        int(
            (
                (drm_df["action"] == "DRM_DECRYPT")
                & (drm_df["approval_id"].fillna("").astype(str).str.strip() == "")
            ).sum()
        )
        if not drm_df.empty and {"action", "approval_id"}.issubset(drm_df.columns)
        else 0
    )

    render_kpi_grid(
        [
            {
                "label": "저장매체 전체",
                "value": media_total,
                "helper": "Mock media inventory",
                "tone": "neutral",
            },
            {
                "label": "발급 중",
                "value": media_issued,
                "helper": "회수 추적 대상",
                "tone": "warning",
            },
            {
                "label": "회수예정일 초과",
                "value": media_overdue,
                "helper": "즉시 확인 필요",
                "tone": "danger",
            },
            {
                "label": "분실 신고",
                "value": media_lost,
                "helper": "사고 조치 대상",
                "tone": "danger",
            },
            {
                "label": "자료반출 신청",
                "value": export_total,
                "helper": "승인 흐름 전체",
                "tone": "neutral",
            },
            {
                "label": "승인 대기/검토",
                "value": export_pending,
                "helper": "검토 중인 요청",
                "tone": "warning",
            },
            {
                "label": "승인 완료",
                "value": export_approved,
                "helper": "정상 승인 건",
                "tone": "success",
            },
            {
                "label": "반려",
                "value": export_rejected,
                "helper": "정책상 불가 건",
                "tone": "danger",
            },
            {
                "label": "사후점검 대기",
                "value": export_post_pending,
                "helper": "반출 이후 확인 필요",
                "tone": "warning",
            },
            {
                "label": "DLP 이벤트",
                "value": dlp_total,
                "helper": "Mock DLP log",
                "tone": "neutral",
            },
            {
                "label": "DLP 확인 필요",
                "value": dlp_review,
                "helper": "위험/검토 이벤트",
                "tone": "danger" if dlp_review else "success",
            },
            {
                "label": "DRM 해제 승인누락",
                "value": drm_missing_approval,
                "helper": "승인번호 공란 탐지",
                "tone": "danger" if drm_missing_approval else "success",
            },
        ]
    )
    render_info_panel(
        "지표 해석 기준",
        "이 화면은 실데이터가 아닌 Mock CSV 기반 포트폴리오 화면입니다. 저장매체 회수, 자료반출 사후점검, 로그 확인 필요 건을 면접 시연용 운영 지표로 묶어 보여줍니다.",
        tone="info",
    )


def render_charts(
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
) -> None:
    render_section_title(
        "3. 현황 차트", "저장매체, 자료반출, DLP/DRM 이벤트 분포를 빠르게 비교합니다."
    )

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown("### 저장매체 상태")
        counts = status_counts(media_df, "media_status")
        if counts.empty:
            st.info("저장매체 데이터가 없습니다.")
        else:
            st.bar_chart(counts, x="구분", y="건수")

    with chart_col2:
        st.markdown("### 자료반출 승인상태")
        counts = status_counts(export_df, "approval_status")
        if counts.empty:
            st.info("자료반출 데이터가 없습니다.")
        else:
            st.bar_chart(counts, x="구분", y="건수")

    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:
        st.markdown("### DLP 이벤트 유형")
        counts = status_counts(dlp_df, "action")
        if counts.empty:
            st.info("DLP 로그 데이터가 없습니다.")
        else:
            st.bar_chart(counts, x="구분", y="건수")

    with chart_col4:
        st.markdown("### DRM 이벤트 유형")
        counts = status_counts(drm_df, "action")
        if counts.empty:
            st.info("DRM 로그 데이터가 없습니다.")
        else:
            st.bar_chart(counts, x="구분", y="건수")


def render_action_required(
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
) -> None:
    render_section_title(
        "4. 확인 필요 항목", "조치 우선순위가 있는 Mock 이벤트를 업무 영역별로 분리합니다."
    )

    issue_cards = [
        {
            "title": "저장매체",
            "body": "회수예정일 초과, 분실 신고, 발급 중 매체를 우선 확인합니다.",
            "meta": "Asset queue",
            "tone": "warning",
        },
        {
            "title": "자료반출",
            "body": "승인번호 누락, 검토 중 요청, 사후점검 대기 건을 확인합니다.",
            "meta": "Approval queue",
            "tone": "warning",
        },
        {
            "title": "DLP 로그",
            "body": "개인메일, USB 쓰기, 승인번호 없는 외부전송 신호를 봅니다.",
            "meta": "Log signal",
            "tone": "danger",
        },
        {
            "title": "DRM 로그",
            "body": "DRM 해제와 권한 변경 이벤트의 승인번호 대조가 핵심입니다.",
            "meta": "DRM signal",
            "tone": "danger",
        },
    ]
    render_card_grid(issue_cards, columns=4)

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "저장매체",
            "자료반출",
            "DLP 로그",
            "DRM 로그",
        ]
    )

    with tab1:
        st.markdown("### 저장매체 확인 필요")
        if media_df.empty or "media_status" not in media_df.columns:
            st.info("저장매체 데이터가 없습니다.")
        else:
            target = media_df[
                media_df["media_status"].fillna("").isin(["OVERDUE", "LOST_REPORTED", "ISSUED"])
            ].copy()
            columns = [
                "media_id",
                "media_type",
                "assigned_user_name",
                "department_name",
                "issued_date",
                "due_date",
                "returned_date",
                "media_status",
                "notes",
            ]
            render_table_caption(
                "Media action queue", "초과, 분실, 발급 중 상태의 저장매체만 표시합니다."
            )
            st.dataframe(
                target[[c for c in columns if c in target.columns]],
                width="stretch",
                hide_index=True,
            )

    with tab2:
        st.markdown("### 자료반출 확인 필요")
        if export_df.empty:
            st.info("자료반출 데이터가 없습니다.")
        else:
            approval_missing = (
                export_df["approval_status"]
                .fillna("")
                .isin(["APPROVED", "EXPORTED", "POST_REVIEW_COMPLETED"])
                & (export_df["approval_id"].fillna("").astype(str).str.strip() == "")
                if {"approval_status", "approval_id"}.issubset(export_df.columns)
                else pd.Series(False, index=export_df.index)
            )
            post_pending = (
                export_df["post_review_status"].fillna("").isin(["PENDING"])
                if "post_review_status" in export_df.columns
                else pd.Series(False, index=export_df.index)
            )
            under_review = (
                export_df["approval_status"].fillna("").isin(["REQUESTED", "UNDER_REVIEW"])
                if "approval_status" in export_df.columns
                else pd.Series(False, index=export_df.index)
            )
            target = export_df[approval_missing | post_pending | under_review].copy()
            columns = [
                "export_id",
                "requester_name",
                "department_name",
                "export_channel",
                "recipient",
                "file_name",
                "file_classification",
                "approval_status",
                "approval_id",
                "post_review_status",
                "notes",
            ]
            render_table_caption(
                "Export approval queue", "승인/사후점검 관점에서 확인할 자료반출 요청입니다."
            )
            st.dataframe(
                target[[c for c in columns if c in target.columns]],
                width="stretch",
                hide_index=True,
            )

    with tab3:
        st.markdown("### DLP 로그 확인 필요")
        if dlp_df.empty or "status" not in dlp_df.columns:
            st.info("DLP 로그 데이터가 없습니다.")
        else:
            target = dlp_df[
                dlp_df["status"].fillna("").isin(["REVIEW_REQUIRED", "RISK", "ACTION_IN_PROGRESS"])
            ].copy()
            columns = [
                "event_id",
                "event_time",
                "user_name",
                "department_name",
                "action",
                "file_name",
                "file_classification",
                "channel",
                "recipient",
                "approval_id",
                "risk_level",
                "status",
                "rule_id",
            ]
            render_table_caption(
                "DLP review queue",
                "Mock DLP 로그 중 REVIEW_REQUIRED/RISK/ACTION_IN_PROGRESS 상태입니다.",
            )
            st.dataframe(
                target[[c for c in columns if c in target.columns]],
                width="stretch",
                hide_index=True,
            )

    with tab4:
        st.markdown("### DRM 로그 확인 필요")
        if drm_df.empty or "status" not in drm_df.columns:
            st.info("DRM 로그 데이터가 없습니다.")
        else:
            target = drm_df[
                drm_df["status"].fillna("").isin(["REVIEW_REQUIRED", "RISK", "ACTION_IN_PROGRESS"])
            ].copy()
            columns = [
                "event_id",
                "event_time",
                "user_name",
                "department_name",
                "action",
                "file_name",
                "file_classification",
                "approval_id",
                "approval_status",
                "risk_level",
                "status",
                "rule_id",
            ]
            render_table_caption(
                "DRM review queue",
                "Mock DRM 로그 중 승인번호 또는 조치상태 확인이 필요한 항목입니다.",
            )
            st.dataframe(
                target[[c for c in columns if c in target.columns]],
                width="stretch",
                hide_index=True,
            )


def render_department_summary(
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
) -> None:
    render_section_title("5. 부서별 요약", "자료반출, DLP, DRM 이벤트를 부서 기준으로 묶어 봅니다.")

    frames: list[pd.DataFrame] = []

    if not export_df.empty and "department_name" in export_df.columns:
        frames.append(export_df.assign(source="자료반출")[["department_name", "source"]])

    if not dlp_df.empty and "department_name" in dlp_df.columns:
        frames.append(dlp_df.assign(source="DLP")[["department_name", "source"]])

    if not drm_df.empty and "department_name" in drm_df.columns:
        frames.append(drm_df.assign(source="DRM")[["department_name", "source"]])

    if not frames:
        st.info("부서별 집계에 사용할 데이터가 없습니다.")
        return

    combined = pd.concat(frames, ignore_index=True)
    summary = (
        combined.groupby(["department_name", "source"])
        .size()
        .reset_index(name="count")
        .pivot_table(
            index="department_name",
            columns="source",
            values="count",
            fill_value=0,
            aggfunc="sum",
        )
        .reset_index()
    )

    render_table_caption(
        "Department summary", "Mock 데이터의 department_name 기준 단순 집계입니다."
    )
    st.dataframe(summary, width="stretch", hide_index=True)


def render_footer() -> None:
    render_page_footer_note(
        "면접 설명 포인트: 저장매체 관리, 자료반출 승인, DLP/DRM Mock 로그 점검, 월별 보고 흐름을 하나의 운영 대시보드로 연결했습니다."
    )
    return

    st.markdown("---")
    st.markdown(
        """
        ### 면접 설명용 한 줄

        > 이 대시보드는 방산기술보호 직무의 저장매체 관리, 자료반출 승인,
        > DLP/DRM Mock 로그 점검, 월별 보고 업무를 가상 데이터 기반으로
        > 한 화면에서 확인할 수 있도록 만든 로컬 실행형 보안운영 화면입니다.
        """
    )


def main() -> None:
    configure_page()
    inject_global_css()
    render_sidebar_nav()
    render_header()

    media_df = load_media_inventory()
    export_df = load_export_requests()
    dlp_df = load_dlp_logs()
    drm_df = load_drm_logs()

    render_data_status(media_df, export_df, dlp_df, drm_df)
    render_top_metrics(media_df, export_df, dlp_df, drm_df)
    render_charts(media_df, export_df, dlp_df, drm_df)
    render_action_required(media_df, export_df, dlp_df, drm_df)
    render_department_summary(export_df, dlp_df, drm_df)
    render_footer()


if __name__ == "__main__":
    main()
