"""
4_log_review.py

Defense-Tech Protection Ops Center
DLP/DRM Mock 로그 점검 페이지

목적:
- DLP/DRM Mock 로그를 기준으로 자료반출 승인번호 누락, 개인메일 전송,
  USB 쓰기, 야간 대량 반출, DRM 해제 승인 누락 의심 이벤트를 점검한다.
- 자료반출 승인대장과 로그를 대조해 확인필요 이벤트를 식별한다.

주의:
- 실제 DLP/DRM 제품을 구현하지 않는다.
- 실제 회사 로그, 실제 방산자료, 실제 내부 시스템 정보를 사용하지 않는다.
- 모든 데이터는 data/ 폴더의 Mock CSV를 기준으로 한다.
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dtpoc.config import APP_TITLE
from dtpoc.data.loader import load_dlp_logs, load_drm_logs, load_export_requests
from dtpoc.domain.labels import (
    DLP_ACTION_LABELS,
    DLP_REVIEW_LABELS,
    DRM_ACTION_LABELS,
    DRM_REVIEW_LABELS,
    RISK_LABELS,
    STATUS_LABELS,
)
from dtpoc.domain.rules import classify_dlp_event, classify_drm_event
from dtpoc.ui.components import (
    filter_panel,
    render_card_grid,
    render_info_panel,
    render_kpi_grid,
    render_mock_data_notice,
    render_page_footer_note,
    render_page_header,
    render_risk_badge,
    render_section_title,
    render_sidebar_nav,
    render_status_badge,
    render_table_caption,
)
from dtpoc.ui.styles import inject_global_css

PAGE_TITLE = "DLP/DRM 로그 점검"


def configure_page() -> None:
    st.set_page_config(
        page_title=f"{APP_TITLE} - {PAGE_TITLE}",
        page_icon="🔎",
        layout="wide",
    )


def add_dlp_display_columns(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    output = df.copy()
    if "action" in output.columns:
        output["행위명"] = output["action"].map(DLP_ACTION_LABELS).fillna(output["action"])
    if "risk_level" in output.columns:
        output["위험도명"] = output["risk_level"].map(RISK_LABELS).fillna(output["risk_level"])
    if "status" in output.columns:
        output["상태명"] = output["status"].map(STATUS_LABELS).fillna(output["status"])

    output["점검결과"] = output.apply(classify_dlp_row, axis=1)
    return output


def add_drm_display_columns(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    output = df.copy()
    if "action" in output.columns:
        output["행위명"] = output["action"].map(DRM_ACTION_LABELS).fillna(output["action"])
    if "risk_level" in output.columns:
        output["위험도명"] = output["risk_level"].map(RISK_LABELS).fillna(output["risk_level"])
    if "status" in output.columns:
        output["상태명"] = output["status"].map(STATUS_LABELS).fillna(output["status"])

    output["점검결과"] = output.apply(classify_drm_row, axis=1)
    return output


def classify_dlp_row(row: pd.Series) -> str:
    return DLP_REVIEW_LABELS.get(classify_dlp_event(row), "확인 필요")


def classify_drm_row(row: pd.Series) -> str:
    return DRM_REVIEW_LABELS.get(classify_drm_event(row), "확인 필요")


def render_header() -> None:
    render_page_header(
        "DLP/DRM Mock 로그 점검",
        "승인번호, 반출수단, 보안등급, 조치상태를 기준으로 확인 필요 이벤트를 선별합니다.",
        icon="LOG",
        meta=["DLP/DRM mock logs", "Approval cross-check", "Review queue"],
    )
    render_mock_data_notice()
    st.markdown(
        render_status_badge("REVIEW_REQUIRED") + render_risk_badge("HIGH"),
        unsafe_allow_html=True,
    )
    return

    st.title("🔎 DLP/DRM Mock 로그 점검")
    st.caption("승인번호 · 반출수단 · 보안등급 · 조치상태 기반 로그 점검")

    st.warning(
        "본 화면은 포트폴리오 목적의 Mock 로그 점검 화면입니다. "
        "실제 DLP/DRM 제품, 실제 회사 보안로그, 실제 방산자료를 사용하지 않습니다."
    )


def render_metrics(dlp_df: pd.DataFrame, drm_df: pd.DataFrame, export_df: pd.DataFrame) -> None:
    render_section_title(
        "1. 로그 점검 요약",
        "DLP/DRM Mock 로그의 확인 필요 이벤트와 조치 완료 현황을 요약합니다.",
    )

    dlp_total = len(dlp_df) if not dlp_df.empty else 0
    drm_total = len(drm_df) if not drm_df.empty else 0
    export_total = len(export_df) if not export_df.empty else 0

    dlp_review = (
        int(dlp_df.apply(classify_dlp_event, axis=1).ne("NORMAL").sum()) if not dlp_df.empty else 0
    )
    drm_review = (
        int(drm_df.apply(classify_drm_event, axis=1).ne("NORMAL").sum()) if not drm_df.empty else 0
    )
    dlp_action_done = (
        int((dlp_df["status"] == "ACTION_COMPLETED").sum())
        if not dlp_df.empty and "status" in dlp_df.columns
        else 0
    )
    drm_action_done = (
        int((drm_df["status"] == "ACTION_COMPLETED").sum())
        if not drm_df.empty and "status" in drm_df.columns
        else 0
    )

    render_kpi_grid(
        [
            {
                "label": "DLP 이벤트",
                "value": dlp_total,
                "helper": "Mock DLP logs",
                "tone": "neutral",
            },
            {
                "label": "DRM 이벤트",
                "value": drm_total,
                "helper": "Mock DRM logs",
                "tone": "neutral",
            },
            {
                "label": "자료반출 신청",
                "value": export_total,
                "helper": "승인대장 대조 기준",
                "tone": "neutral",
            },
            {
                "label": "전체 확인 필요",
                "value": dlp_review + drm_review,
                "helper": "규칙 기반 점검 대상",
                "tone": "danger" if dlp_review + drm_review else "success",
            },
            {
                "label": "DLP 확인 필요",
                "value": dlp_review,
                "helper": "개인메일/USB/승인누락 등",
                "tone": "danger" if dlp_review else "success",
            },
            {
                "label": "DRM 확인 필요",
                "value": drm_review,
                "helper": "DRM 해제/권한 변경 등",
                "tone": "danger" if drm_review else "success",
            },
            {
                "label": "DLP 조치완료",
                "value": dlp_action_done,
                "helper": "조치 완료 로그",
                "tone": "success",
            },
            {
                "label": "DRM 조치완료",
                "value": drm_action_done,
                "helper": "조치 완료 로그",
                "tone": "success",
            },
        ]
    )
    render_info_panel(
        "점검 범위",
        "이 화면은 실제 DLP/DRM 제품이 아니라 Mock 로그를 읽어 승인번호 누락, 개인메일 수신자, USB 쓰기, DRM 해제 승인누락 같은 검토 신호를 설명하는 포트폴리오 화면입니다.",
        tone="info",
    )
    return

    st.markdown("## 1. 로그 점검 요약")

    dlp_display = add_dlp_display_columns(dlp_df)
    drm_display = add_drm_display_columns(drm_df)

    dlp_total = len(dlp_df) if not dlp_df.empty else 0
    drm_total = len(drm_df) if not drm_df.empty else 0
    export_total = len(export_df) if not export_df.empty else 0

    dlp_review = (
        int((dlp_display["점검결과"] != "정상").sum())
        if not dlp_display.empty and "점검결과" in dlp_display.columns
        else 0
    )
    drm_review = (
        int((drm_display["점검결과"] != "정상").sum())
        if not drm_display.empty and "점검결과" in drm_display.columns
        else 0
    )
    dlp_action_done = (
        int((dlp_df["status"] == "ACTION_COMPLETED").sum())
        if not dlp_df.empty and "status" in dlp_df.columns
        else 0
    )
    drm_action_done = (
        int((drm_df["status"] == "ACTION_COMPLETED").sum())
        if not drm_df.empty and "status" in drm_df.columns
        else 0
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("DLP 이벤트", dlp_total)
    col2.metric("DRM 이벤트", drm_total)
    col3.metric("자료반출 신청", export_total)
    col4.metric("전체 확인필요", dlp_review + drm_review)

    col5, col6, col7, col8 = st.columns(4)
    col5.metric("DLP 확인필요", dlp_review)
    col6.metric("DRM 확인필요", drm_review)
    col7.metric("DLP 조치완료", dlp_action_done)
    col8.metric("DRM 조치완료", drm_action_done)


def render_filters(df: pd.DataFrame, label_prefix: str) -> pd.DataFrame:
    if df.empty:
        return df

    with filter_panel(
        f"{label_prefix} 필터",
        "부서, 행위, 조치상태, 검색어로 로그 범위를 좁혀 확인 필요 이벤트를 빠르게 찾습니다.",
    ):
        col1, col2, col3 = st.columns(3)

        with col1:
            department_options = sorted(
                [
                    v
                    for v in df.get("department_name", pd.Series(dtype=str))
                    .dropna()
                    .astype(str)
                    .unique()
                    .tolist()
                    if v.strip()
                ]
            )
            selected_departments = st.multiselect(
                f"{label_prefix} 부서",
                options=department_options,
                default=department_options,
            )

        with col2:
            action_options = (
                sorted(df["action"].dropna().astype(str).unique().tolist())
                if "action" in df.columns
                else []
            )
            selected_actions = st.multiselect(
                f"{label_prefix} 행위",
                options=action_options,
                default=action_options,
            )

        with col3:
            status_options = (
                sorted(df["status"].dropna().astype(str).unique().tolist())
                if "status" in df.columns
                else []
            )
            selected_statuses = st.multiselect(
                f"{label_prefix} 상태",
                options=status_options,
                default=status_options,
                format_func=lambda value: STATUS_LABELS.get(value, value),
            )

        keyword = st.text_input(
            f"{label_prefix} 검색어",
            placeholder="사용자, 파일명, 승인번호, 규칙ID 검색",
        )

    filtered = df.copy()

    if selected_departments and "department_name" in filtered.columns:
        filtered = filtered[filtered["department_name"].astype(str).isin(selected_departments)]

    if selected_actions and "action" in filtered.columns:
        filtered = filtered[filtered["action"].astype(str).isin(selected_actions)]

    if selected_statuses and "status" in filtered.columns:
        filtered = filtered[filtered["status"].astype(str).isin(selected_statuses)]

    if keyword:
        keyword_lower = keyword.lower()
        search_columns = [
            "event_id",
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
        existing_cols = [col for col in search_columns if col in filtered.columns]
        if existing_cols:
            mask = (
                filtered[existing_cols]
                .astype(str)
                .apply(
                    lambda row: row.str.lower().str.contains(keyword_lower, na=False).any(),
                    axis=1,
                )
            )
            filtered = filtered[mask]

    return filtered


def render_dlp_table(df: pd.DataFrame) -> None:
    render_section_title(
        "DLP Mock 로그", "외부전송, USB 쓰기, 개인메일 수신자, 승인번호 누락 신호를 확인합니다."
    )

    if df.empty:
        st.info("DLP 로그 데이터가 없습니다.")
        return

    display_df = add_dlp_display_columns(df)
    columns = [
        "event_id",
        "event_time",
        "user_name",
        "department_name",
        "행위명",
        "file_name",
        "file_classification",
        "channel",
        "recipient",
        "approval_id",
        "위험도명",
        "상태명",
        "점검결과",
        "rule_id",
    ]
    existing = [col for col in columns if col in display_df.columns]

    render_table_caption(
        "DLP filtered logs", "필터 결과에 표시된 DLP Mock 이벤트와 규칙 기반 점검결과입니다."
    )
    st.dataframe(display_df[existing], width="stretch", hide_index=True)

    st.download_button(
        label="DLP 필터 결과 CSV 다운로드",
        data=display_df.to_csv(index=False, encoding="utf-8-sig"),
        file_name="dlp_logs_filtered.csv",
        mime="text/csv",
    )


def render_drm_table(df: pd.DataFrame) -> None:
    render_section_title(
        "DRM Mock 로그", "DRM 해제, 권한 변경, 출력권한, 승인번호 누락 신호를 확인합니다."
    )

    if df.empty:
        st.info("DRM 로그 데이터가 없습니다.")
        return

    display_df = add_drm_display_columns(df)
    columns = [
        "event_id",
        "event_time",
        "user_name",
        "department_name",
        "행위명",
        "file_name",
        "file_classification",
        "approval_id",
        "approval_status",
        "위험도명",
        "상태명",
        "점검결과",
        "rule_id",
    ]
    existing = [col for col in columns if col in display_df.columns]

    render_table_caption(
        "DRM filtered logs", "필터 결과에 표시된 DRM Mock 이벤트와 규칙 기반 점검결과입니다."
    )
    st.dataframe(display_df[existing], width="stretch", hide_index=True)

    st.download_button(
        label="DRM 필터 결과 CSV 다운로드",
        data=display_df.to_csv(index=False, encoding="utf-8-sig"),
        file_name="drm_logs_filtered.csv",
        mime="text/csv",
    )


def render_review_tabs(dlp_df: pd.DataFrame, drm_df: pd.DataFrame) -> None:
    render_section_title(
        "3. 확인 필요 이벤트",
        "승인번호, 개인메일, USB 쓰기, DRM 해제, 조치 완료 이벤트를 탭으로 분리합니다.",
    )
    render_card_grid(
        [
            {
                "title": "승인번호 누락",
                "body": "반출 승인대장과 대조할 핵심 점검 신호입니다.",
                "tone": "danger",
                "meta": "Approval",
            },
            {
                "title": "개인메일",
                "body": "외부 수신자 중 개인메일 도메인을 분리해 확인합니다.",
                "tone": "warning",
                "meta": "Recipient",
            },
            {
                "title": "USB 쓰기",
                "body": "저장매체 발급·회수 이력과 함께 확인할 이벤트입니다.",
                "tone": "warning",
                "meta": "Media",
            },
            {
                "title": "DRM 해제",
                "body": "문서 보호 상태 변경과 승인번호를 함께 점검합니다.",
                "tone": "danger",
                "meta": "DRM",
            },
        ],
        columns=4,
    )

    dlp_display = add_dlp_display_columns(dlp_df)
    drm_display = add_drm_display_columns(drm_df)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "승인번호 누락",
            "개인메일",
            "USB 쓰기",
            "DRM 해제",
            "조치완료",
        ]
    )

    with tab1:
        st.markdown("### 승인번호 누락 의심")
        dlp_target = (
            dlp_display[
                dlp_display["점검결과"].isin(["승인번호 없는 외부전송", "보안등급 자료 승인 누락"])
            ]
            if not dlp_display.empty and "점검결과" in dlp_display.columns
            else pd.DataFrame()
        )
        drm_target = (
            drm_display[
                drm_display["점검결과"].isin(
                    ["승인번호 없는 DRM 해제", "보안등급 자료 DRM 해제 확인"]
                )
            ]
            if not drm_display.empty and "점검결과" in drm_display.columns
            else pd.DataFrame()
        )
        render_combined_review(dlp_target, drm_target)

    with tab2:
        st.markdown("### 개인메일 수신자 포함")
        dlp_target = (
            dlp_display[dlp_display["점검결과"].isin(["개인메일 수신자 포함"])]
            if not dlp_display.empty and "점검결과" in dlp_display.columns
            else pd.DataFrame()
        )
        render_dlp_brief(dlp_target, "개인메일 수신자 포함 이벤트가 없습니다.")

    with tab3:
        st.markdown("### USB 쓰기 이벤트")
        dlp_target = (
            dlp_display[dlp_display["action"].fillna("") == "USB_WRITE"]
            if not dlp_display.empty and "action" in dlp_display.columns
            else pd.DataFrame()
        )
        render_dlp_brief(dlp_target, "USB 쓰기 이벤트가 없습니다.")

    with tab4:
        st.markdown("### DRM 해제 이벤트")
        drm_target = (
            drm_display[drm_display["action"].fillna("") == "DRM_DECRYPT"]
            if not drm_display.empty and "action" in drm_display.columns
            else pd.DataFrame()
        )
        render_drm_brief(drm_target, "DRM 해제 이벤트가 없습니다.")

    with tab5:
        st.markdown("### 조치 완료 이벤트")
        dlp_done = (
            dlp_display[dlp_display["status"].fillna("") == "ACTION_COMPLETED"]
            if not dlp_display.empty and "status" in dlp_display.columns
            else pd.DataFrame()
        )
        drm_done = (
            drm_display[drm_display["status"].fillna("") == "ACTION_COMPLETED"]
            if not drm_display.empty and "status" in drm_display.columns
            else pd.DataFrame()
        )
        render_combined_review(dlp_done, drm_done)


def render_combined_review(dlp_df: pd.DataFrame, drm_df: pd.DataFrame) -> None:
    if dlp_df.empty and drm_df.empty:
        st.info("표시할 이벤트가 없습니다.")
        return

    if not dlp_df.empty:
        st.markdown("#### DLP")
        render_dlp_brief(dlp_df, "DLP 이벤트가 없습니다.")

    if not drm_df.empty:
        st.markdown("#### DRM")
        render_drm_brief(drm_df, "DRM 이벤트가 없습니다.")


def render_dlp_brief(df: pd.DataFrame, empty_message: str) -> None:
    if df.empty:
        st.info(empty_message)
        return

    columns = [
        "event_id",
        "event_time",
        "user_name",
        "department_name",
        "행위명",
        "file_name",
        "file_classification",
        "channel",
        "recipient",
        "approval_id",
        "위험도명",
        "상태명",
        "점검결과",
        "rule_id",
    ]
    existing = [col for col in columns if col in df.columns]
    render_table_caption("DLP review queue", "확인 필요 탭 조건에 해당하는 DLP 이벤트입니다.")
    st.dataframe(df[existing], width="stretch", hide_index=True)


def render_drm_brief(df: pd.DataFrame, empty_message: str) -> None:
    if df.empty:
        st.info(empty_message)
        return

    columns = [
        "event_id",
        "event_time",
        "user_name",
        "department_name",
        "행위명",
        "file_name",
        "file_classification",
        "approval_id",
        "approval_status",
        "위험도명",
        "상태명",
        "점검결과",
        "rule_id",
    ]
    existing = [col for col in columns if col in df.columns]
    render_table_caption("DRM review queue", "확인 필요 탭 조건에 해당하는 DRM 이벤트입니다.")
    st.dataframe(df[existing], width="stretch", hide_index=True)


def render_approval_crosscheck(
    dlp_df: pd.DataFrame, drm_df: pd.DataFrame, export_df: pd.DataFrame
) -> None:
    render_section_title(
        "4. 자료반출 승인대장 대조",
        "로그의 승인번호가 Mock 자료반출 승인대장에 존재하는지 확인합니다.",
    )

    if export_df.empty:
        st.info("자료반출 승인대장이 없어 승인번호 대조를 수행할 수 없습니다.")
        return

    approval_ids = set(
        export_df.get("approval_id", pd.Series(dtype=str))
        .dropna()
        .astype(str)
        .str.strip()
        .loc[lambda s: s != ""]
        .tolist()
    )

    dlp_display = add_dlp_display_columns(dlp_df)
    drm_display = add_drm_display_columns(drm_df)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### DLP 승인번호 대조")
        if dlp_display.empty or "approval_id" not in dlp_display.columns:
            st.info("DLP 승인번호 대조 데이터가 없습니다.")
        else:
            dlp_check = dlp_display.copy()
            dlp_check["승인대장존재"] = (
                dlp_check["approval_id"]
                .fillna("")
                .astype(str)
                .str.strip()
                .apply(
                    lambda value: (
                        "있음" if value in approval_ids else ("없음" if value else "승인번호 없음")
                    )
                )
            )
            target = dlp_check[dlp_check["승인대장존재"] != "있음"]
            columns = [
                "event_id",
                "event_time",
                "user_name",
                "department_name",
                "행위명",
                "file_name",
                "channel",
                "approval_id",
                "승인대장존재",
                "점검결과",
            ]
            render_table_caption(
                "DLP approval cross-check", "승인번호가 없거나 승인대장에 없는 DLP 로그입니다."
            )
            st.dataframe(
                target[[c for c in columns if c in target.columns]],
                width="stretch",
                hide_index=True,
            )

    with col2:
        st.markdown("### DRM 승인번호 대조")
        if drm_display.empty or "approval_id" not in drm_display.columns:
            st.info("DRM 승인번호 대조 데이터가 없습니다.")
        else:
            drm_check = drm_display.copy()
            drm_check["승인대장존재"] = (
                drm_check["approval_id"]
                .fillna("")
                .astype(str)
                .str.strip()
                .apply(
                    lambda value: (
                        "있음" if value in approval_ids else ("없음" if value else "승인번호 없음")
                    )
                )
            )
            target = drm_check[drm_check["승인대장존재"] != "있음"]
            columns = [
                "event_id",
                "event_time",
                "user_name",
                "department_name",
                "행위명",
                "file_name",
                "approval_id",
                "승인대장존재",
                "점검결과",
            ]
            render_table_caption(
                "DRM approval cross-check", "승인번호가 없거나 승인대장에 없는 DRM 로그입니다."
            )
            st.dataframe(
                target[[c for c in columns if c in target.columns]],
                width="stretch",
                hide_index=True,
            )


def render_charts(dlp_df: pd.DataFrame, drm_df: pd.DataFrame) -> None:
    render_section_title(
        "5. 로그 집계", "행위와 점검결과 기준으로 DLP/DRM Mock 로그 분포를 확인합니다."
    )

    dlp_display = add_dlp_display_columns(dlp_df)
    drm_display = add_drm_display_columns(drm_df)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### DLP 행위별 건수")
        if dlp_display.empty or "행위명" not in dlp_display.columns:
            st.info("DLP 데이터가 없습니다.")
        else:
            counts = dlp_display["행위명"].value_counts().reset_index()
            counts.columns = ["행위", "건수"]
            st.bar_chart(counts, x="행위", y="건수")

    with col2:
        st.markdown("### DRM 행위별 건수")
        if drm_display.empty or "행위명" not in drm_display.columns:
            st.info("DRM 데이터가 없습니다.")
        else:
            counts = drm_display["행위명"].value_counts().reset_index()
            counts.columns = ["행위", "건수"]
            st.bar_chart(counts, x="행위", y="건수")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("### DLP 점검결과")
        if dlp_display.empty or "점검결과" not in dlp_display.columns:
            st.info("DLP 데이터가 없습니다.")
        else:
            counts = dlp_display["점검결과"].value_counts().reset_index()
            counts.columns = ["점검결과", "건수"]
            st.bar_chart(counts, x="점검결과", y="건수")

    with col4:
        st.markdown("### DRM 점검결과")
        if drm_display.empty or "점검결과" not in drm_display.columns:
            st.info("DRM 데이터가 없습니다.")
        else:
            counts = drm_display["점검결과"].value_counts().reset_index()
            counts.columns = ["점검결과", "건수"]
            st.bar_chart(counts, x="점검결과", y="건수")


def render_rule_notes() -> None:
    render_section_title(
        "6. 탐지 규칙 요약",
        "규칙은 실제 솔루션 연동이 아니라 Mock 로그 검토 기준을 설명하기 위한 예시입니다.",
    )

    st.markdown(
        """
        | 규칙 | 설명 | 결과 |
        |---|---|---|
        | DLP-R001 | 승인번호 없는 외부전송 | 확인 필요 |
        | DLP-R002 | 야간 시간대 대량 반출 | 확인 필요 |
        | DLP-R003 | USB 쓰기 이벤트 | 저장매체 승인/회수 확인 |
        | DLP-R004 | 개인메일 수신자 포함 | 확인 필요 |
        | DLP-R005 | 보안등급 높은 파일의 승인 누락 | 위험 |
        | DRM-R001 | 승인번호 없는 DRM 해제 | 확인 필요 |
        | DRM-R002 | 보안등급 자료 DRM 해제 | 확인 필요 |
        | DRM-R003 | 권한 변경 반복 가능성 | 확인 필요 |
        | DRM-R004 | 출력권한 부여 후 반출 가능성 | 확인 필요 |
        """
    )


def render_footer() -> None:
    render_page_footer_note(
        "면접 설명 포인트: Mock DLP/DRM 로그와 자료반출 승인대장을 대조해 확인 필요 이벤트를 선별하는 보안운영 흐름을 구현했습니다."
    )
    return

    st.markdown("---")
    st.markdown(
        """
        ### 면접 설명용 한 줄

        > DLP와 DRM 로그는 단독으로 보는 것이 아니라 자료반출 승인번호와
        > 대조해야 의미가 있다고 판단해, 승인번호 없는 외부전송과 DRM 해제,
        > USB 쓰기, 개인메일 전송, 야간 대량 반출을 확인필요 이벤트로
        > 분류하도록 설계했습니다.
        """
    )


def main() -> None:
    configure_page()
    inject_global_css()
    render_sidebar_nav()
    render_header()

    dlp_df = load_dlp_logs()
    drm_df = load_drm_logs()
    export_df = load_export_requests()

    render_metrics(dlp_df, drm_df, export_df)

    render_section_title(
        "2. 로그 상세 조회", "DLP/DRM Mock 로그를 분리해서 필터링하고 다운로드할 수 있습니다."
    )

    tab1, tab2 = st.tabs(["DLP Mock 로그", "DRM Mock 로그"])

    with tab1:
        filtered_dlp = render_filters(dlp_df, "DLP")
        render_dlp_table(filtered_dlp)

    with tab2:
        filtered_drm = render_filters(drm_df, "DRM")
        render_drm_table(filtered_drm)

    render_review_tabs(dlp_df, drm_df)
    render_approval_crosscheck(dlp_df, drm_df, export_df)
    render_charts(dlp_df, drm_df)
    render_rule_notes()
    render_footer()


if __name__ == "__main__":
    main()
