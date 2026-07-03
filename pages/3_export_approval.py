"""
3_export_approval.py

Defense-Tech Protection Ops Center
자료반출 신청·승인 관리 페이지

목적:
- 자료반출 신청, 승인, 반려, 반출완료, 사후점검 상태를 관리한다.
- 승인번호 누락, 개인메일 수신자, 사후점검 미완료, 보안등급 높은 자료 반출을 식별한다.

주의:
- 실제 회사 자료, 실제 방산자료, 실제 반출 이력, 실제 내부 승인정보를 사용하지 않는다.
- 모든 데이터는 data/mock_export_requests.csv의 Mock 데이터를 기준으로 한다.
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dtpoc.config import APP_TITLE
from dtpoc.data.loader import load_export_requests
from dtpoc.domain.labels import (
    APPROVAL_STATUS_LABELS,
    CHANNEL_LABELS,
    CLASSIFICATION_LABELS,
    EXPORT_REVIEW_LABELS,
    POST_REVIEW_LABELS,
)
from dtpoc.domain.rules import classify_export_request
from dtpoc.ui.components import (
    filter_panel,
    render_info_panel,
    render_kpi_grid,
    render_mock_data_notice,
    render_page_footer_note,
    render_page_header,
    render_section_title,
    render_sidebar_nav,
    render_table_caption,
    render_workflow_steps,
)
from dtpoc.ui.styles import inject_global_css

PAGE_TITLE = "자료반출 신청·승인"


def configure_page() -> None:
    st.set_page_config(
        page_title=f"{APP_TITLE} - {PAGE_TITLE}",
        page_icon="📤",
        layout="wide",
    )


@st.cache_data(show_spinner=False)
def load_export_data() -> pd.DataFrame:
    df = load_export_requests()

    for col in ["requested_at", "exported_at"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df


def add_display_columns(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    output = df.copy()

    if "export_channel" in output.columns:
        output["반출수단명"] = (
            output["export_channel"].map(CHANNEL_LABELS).fillna(output["export_channel"])
        )

    if "file_classification" in output.columns:
        output["보안등급명"] = (
            output["file_classification"]
            .map(CLASSIFICATION_LABELS)
            .fillna(output["file_classification"])
        )

    if "approval_status" in output.columns:
        output["승인상태명"] = (
            output["approval_status"].map(APPROVAL_STATUS_LABELS).fillna(output["approval_status"])
        )

    if "post_review_status" in output.columns:
        output["사후점검명"] = (
            output["post_review_status"]
            .map(POST_REVIEW_LABELS)
            .fillna(output["post_review_status"])
        )

    output["점검결과"] = output.apply(classify_export_row, axis=1)

    return output


def classify_export_row(row: pd.Series) -> str:
    return EXPORT_REVIEW_LABELS.get(classify_export_request(row), "확인 필요")


def render_header() -> None:
    render_page_header(
        "자료반출 신청·승인 관리",
        "반출 신청, 승인번호, 반출수단, 보안등급, 사후점검 상태를 승인 워크플로우 관점에서 확인합니다.",
        icon="APPROVAL",
        meta=["Export workflow", "Approval evidence", "Post-review tracking"],
    )
    render_mock_data_notice()
    return

    st.title("📤 자료반출 신청·승인 관리")
    st.caption("자료반출 신청 · 승인번호 · 반출수단 · 보안등급 · 사후점검 상태 관리")

    st.warning(
        "본 화면은 포트폴리오 목적의 Mock 자료반출 관리 화면입니다. "
        "실제 회사 자료, 실제 방산자료, 실제 승인정보를 사용하지 않습니다."
    )


def render_metrics(df: pd.DataFrame) -> None:
    render_section_title(
        "1. 자료반출 승인 현황",
        "승인 대기, 반출 완료, 사후점검 대기, 확인 필요 건을 한눈에 보는 요약 지표입니다.",
    )
    render_workflow_steps(
        [
            {
                "title": "신청",
                "body": "반출자, 수신자, 파일, 목적을 기록합니다.",
                "tone": "neutral",
            },
            {
                "title": "검토",
                "body": "보안등급, 수신처, 반출수단을 확인합니다.",
                "tone": "warning",
            },
            {
                "title": "승인번호",
                "body": "승인 완료 건은 승인번호를 증빙으로 남깁니다.",
                "tone": "success",
            },
            {
                "title": "사후점검",
                "body": "반출 완료 후 회수·삭제·조치 상태를 추적합니다.",
                "tone": "report",
            },
        ],
        columns=4,
    )

    if df.empty:
        st.info("mock_export_requests.csv 파일이 없거나 비어 있습니다.")
        return

    total = len(df)
    requested = (
        int(df["approval_status"].isin(["REQUESTED", "UNDER_REVIEW"]).sum())
        if "approval_status" in df.columns
        else 0
    )
    approved = (
        int((df["approval_status"] == "APPROVED").sum()) if "approval_status" in df.columns else 0
    )
    exported = (
        int((df["approval_status"] == "EXPORTED").sum()) if "approval_status" in df.columns else 0
    )
    post_completed = (
        int((df["approval_status"] == "POST_REVIEW_COMPLETED").sum())
        if "approval_status" in df.columns
        else 0
    )
    rejected = (
        int((df["approval_status"] == "REJECTED").sum()) if "approval_status" in df.columns else 0
    )
    post_pending = (
        int((df["post_review_status"] == "PENDING").sum())
        if "post_review_status" in df.columns
        else 0
    )
    review_required = int(df.apply(classify_export_request, axis=1).ne("NORMAL").sum())

    render_kpi_grid(
        [
            {
                "label": "전체 신청",
                "value": total,
                "helper": "Mock export requests",
                "tone": "neutral",
            },
            {
                "label": "신청/검토 중",
                "value": requested,
                "helper": "승인 전 검토 대상",
                "tone": "warning",
            },
            {"label": "승인", "value": approved, "helper": "승인번호 확인 대상", "tone": "success"},
            {
                "label": "반려",
                "value": rejected,
                "helper": "정책상 불가 또는 보완 필요",
                "tone": "danger",
            },
            {
                "label": "반출 완료",
                "value": exported,
                "helper": "반출 이력 관리 대상",
                "tone": "neutral",
            },
            {
                "label": "사후점검 완료",
                "value": post_completed,
                "helper": "증빙 정리 완료",
                "tone": "success",
            },
            {
                "label": "사후점검 대기",
                "value": post_pending,
                "helper": "반출 이후 추적 필요",
                "tone": "warning",
            },
            {
                "label": "확인 필요",
                "value": review_required,
                "helper": "승인번호/수신자/사후점검 규칙",
                "tone": "danger" if review_required else "success",
            },
        ]
    )
    render_info_panel(
        "운영 관점",
        "자료반출 통제는 승인번호, 수신처, 반출수단, 보안등급, 사후점검을 함께 확인해야 감사 대응 증빙으로 설명할 수 있습니다.",
        tone="info",
    )
    return

    st.markdown("## 1. 자료반출 현황 요약")

    if df.empty:
        st.info("mock_export_requests.csv 파일이 없거나 비어 있습니다.")
        return

    total = len(df)
    requested = (
        int(df["approval_status"].isin(["REQUESTED", "UNDER_REVIEW"]).sum())
        if "approval_status" in df.columns
        else 0
    )
    approved = (
        int((df["approval_status"] == "APPROVED").sum()) if "approval_status" in df.columns else 0
    )
    exported = (
        int((df["approval_status"] == "EXPORTED").sum()) if "approval_status" in df.columns else 0
    )
    post_completed = (
        int((df["approval_status"] == "POST_REVIEW_COMPLETED").sum())
        if "approval_status" in df.columns
        else 0
    )
    rejected = (
        int((df["approval_status"] == "REJECTED").sum()) if "approval_status" in df.columns else 0
    )
    post_pending = (
        int((df["post_review_status"] == "PENDING").sum())
        if "post_review_status" in df.columns
        else 0
    )

    display_df = add_display_columns(df)
    review_required = (
        int((display_df["점검결과"] != "정상").sum()) if "점검결과" in display_df.columns else 0
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("전체 신청", total)
    col2.metric("신청/검토 중", requested)
    col3.metric("승인", approved)
    col4.metric("반려", rejected)

    col5, col6, col7, col8 = st.columns(4)
    col5.metric("반출 완료", exported)
    col6.metric("사후점검 완료", post_completed)
    col7.metric("사후점검 대기", post_pending)
    col8.metric("확인 필요", review_required)


def render_filters(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    with filter_panel(
        "2. 필터", "반출수단, 보안등급, 승인상태, 부서, 검색어로 승인대장을 좁혀봅니다."
    ):
        col1, col2, col3 = st.columns(3)

        with col1:
            channel_options = (
                sorted(df["export_channel"].dropna().astype(str).unique().tolist())
                if "export_channel" in df.columns
                else []
            )
            selected_channels = st.multiselect(
                "반출수단",
                options=channel_options,
                default=channel_options,
                format_func=lambda value: CHANNEL_LABELS.get(value, value),
            )

        with col2:
            class_options = (
                sorted(df["file_classification"].dropna().astype(str).unique().tolist())
                if "file_classification" in df.columns
                else []
            )
            selected_classes = st.multiselect(
                "보안등급",
                options=class_options,
                default=class_options,
                format_func=lambda value: CLASSIFICATION_LABELS.get(value, value),
            )

        with col3:
            status_options = (
                sorted(df["approval_status"].dropna().astype(str).unique().tolist())
                if "approval_status" in df.columns
                else []
            )
            selected_statuses = st.multiselect(
                "승인상태",
                options=status_options,
                default=status_options,
                format_func=lambda value: APPROVAL_STATUS_LABELS.get(value, value),
            )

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
            "부서",
            options=department_options,
            default=department_options,
        )

        keyword = st.text_input(
            "검색어", placeholder="신청번호, 신청자, 파일명, 수신자, 승인번호 검색"
        )

    filtered = df.copy()

    if selected_channels and "export_channel" in filtered.columns:
        filtered = filtered[filtered["export_channel"].astype(str).isin(selected_channels)]

    if selected_classes and "file_classification" in filtered.columns:
        filtered = filtered[filtered["file_classification"].astype(str).isin(selected_classes)]

    if selected_statuses and "approval_status" in filtered.columns:
        filtered = filtered[filtered["approval_status"].astype(str).isin(selected_statuses)]

    if selected_departments and "department_name" in filtered.columns:
        filtered = filtered[filtered["department_name"].astype(str).isin(selected_departments)]

    if keyword:
        keyword_lower = keyword.lower()
        search_columns = [
            "export_id",
            "requester_name",
            "department_name",
            "export_channel",
            "recipient",
            "file_name",
            "file_classification",
            "export_purpose",
            "approver_name",
            "approval_status",
            "approval_id",
            "notes",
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


def render_export_table(df: pd.DataFrame) -> None:
    render_section_title(
        "3. 자료반출 신청·승인 대장",
        "승인번호, 반출수단, 보안등급, 사후점검 상태를 함께 확인합니다.",
    )

    if df.empty:
        st.info("표시할 자료반출 데이터가 없습니다.")
        return

    display_df = add_display_columns(df)

    columns = [
        "export_id",
        "requester_name",
        "department_name",
        "반출수단명",
        "recipient",
        "file_name",
        "보안등급명",
        "export_purpose",
        "requested_at",
        "approver_name",
        "승인상태명",
        "approval_id",
        "exported_at",
        "사후점검명",
        "점검결과",
        "notes",
    ]
    existing = [col for col in columns if col in display_df.columns]

    render_table_caption("Export approval ledger", "필터 결과 기준 자료반출 승인대장입니다.")
    st.dataframe(
        display_df[existing],
        width="stretch",
        hide_index=True,
    )

    csv = display_df.to_csv(index=False, encoding="utf-8-sig")
    st.download_button(
        label="CSV 다운로드",
        data=csv,
        file_name="export_requests_filtered.csv",
        mime="text/csv",
    )


def render_review_sections(df: pd.DataFrame) -> None:
    render_section_title(
        "4. 확인 필요 자료반출",
        "승인번호 누락, 개인메일, 사후점검 미완료, 보안등급 자료를 분리합니다.",
    )

    if df.empty:
        st.info("자료반출 데이터가 없습니다.")
        return

    display_df = add_display_columns(df)

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "승인번호 누락",
            "개인메일",
            "사후점검 미완료",
            "보안등급 자료",
        ]
    )

    with tab1:
        target = display_df[display_df["점검결과"].isin(["승인번호 누락"])]
        render_small_table(target, "승인번호 누락 의심 건이 없습니다.")

    with tab2:
        target = display_df[display_df["점검결과"].isin(["개인메일 수신자 확인"])]
        render_small_table(target, "개인메일 수신자 확인 대상이 없습니다.")

    with tab3:
        target = display_df[display_df["점검결과"].isin(["사후점검 필요"])]
        render_small_table(target, "사후점검 미완료 건이 없습니다.")

    with tab4:
        target = display_df[
            display_df["file_classification"].fillna("").isin(["CONFIDENTIAL", "RESTRICTED"])
        ]
        render_small_table(target, "보안등급 높은 자료 반출 건이 없습니다.")


def render_small_table(df: pd.DataFrame, empty_message: str) -> None:
    if df.empty:
        st.info(empty_message)
        return

    columns = [
        "export_id",
        "requester_name",
        "department_name",
        "반출수단명",
        "recipient",
        "file_name",
        "보안등급명",
        "승인상태명",
        "approval_id",
        "사후점검명",
        "점검결과",
        "notes",
    ]
    existing = [col for col in columns if col in df.columns]

    render_table_caption("Review queue", "선택한 조건에 해당하는 확인 필요 자료반출입니다.")
    st.dataframe(df[existing], width="stretch", hide_index=True)


def render_charts(df: pd.DataFrame) -> None:
    render_section_title(
        "5. 자료반출 집계", "반출수단, 보안등급, 승인상태, 점검결과 기준으로 현황을 봅니다."
    )

    if df.empty:
        st.info("집계할 자료반출 데이터가 없습니다.")
        return

    display_df = add_display_columns(df)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 반출수단별 현황")
        if "반출수단명" in display_df.columns:
            counts = display_df["반출수단명"].value_counts().reset_index()
            counts.columns = ["반출수단", "건수"]
            st.bar_chart(counts, x="반출수단", y="건수")

    with col2:
        st.markdown("### 보안등급별 현황")
        if "보안등급명" in display_df.columns:
            counts = display_df["보안등급명"].value_counts().reset_index()
            counts.columns = ["보안등급", "건수"]
            st.bar_chart(counts, x="보안등급", y="건수")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("### 승인상태별 현황")
        if "승인상태명" in display_df.columns:
            counts = display_df["승인상태명"].value_counts().reset_index()
            counts.columns = ["승인상태", "건수"]
            st.bar_chart(counts, x="승인상태", y="건수")

    with col4:
        st.markdown("### 점검결과별 현황")
        if "점검결과" in display_df.columns:
            counts = display_df["점검결과"].value_counts().reset_index()
            counts.columns = ["점검결과", "건수"]
            st.bar_chart(counts, x="점검결과", y="건수")


def render_mock_approval_form() -> None:
    render_section_title(
        "6. 신규 자료반출 신청 Mock", "실제 CSV를 수정하지 않는 화면 시연용 입력폼입니다."
    )

    st.caption(
        "이 입력폼은 실제 CSV 파일을 수정하지 않는 시연용입니다. 입력값은 화면에서만 확인합니다."
    )

    with st.form("mock_export_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            export_id = st.text_input("신청번호", value="EXP-2026-NEW")
            requester_name = st.text_input("신청자", value="가상사용자")

        with col2:
            department_name = st.text_input("부서", value="가상부서")
            export_channel = st.selectbox(
                "반출수단",
                options=list(CHANNEL_LABELS.keys()),
                format_func=lambda value: CHANNEL_LABELS.get(value, value),
            )

        with col3:
            file_classification = st.selectbox(
                "보안등급",
                options=list(CLASSIFICATION_LABELS.keys()),
                index=2,
                format_func=lambda value: CLASSIFICATION_LABELS.get(value, value),
            )
            recipient = st.text_input("수신자", value="partner@example.com")

        file_name = st.text_input("파일명", value="mock_export_file.xlsx")
        export_purpose = st.text_area("반출 목적", value="협업 검토용 Mock")
        approval_status = st.selectbox(
            "승인상태",
            options=list(APPROVAL_STATUS_LABELS.keys()),
            index=1,
            format_func=lambda value: APPROVAL_STATUS_LABELS.get(value, value),
        )

        submitted = st.form_submit_button("신청 등록 시연")

    if submitted:
        approval_id = (
            "APR-2026-NEW"
            if approval_status in {"APPROVED", "EXPORTED", "POST_REVIEW_COMPLETED"}
            else ""
        )
        st.success("Mock 자료반출 신청 입력값이 생성되었습니다. 실제 파일에는 저장하지 않았습니다.")
        st.json(
            {
                "export_id": export_id,
                "requester_name": requester_name,
                "department_name": department_name,
                "export_channel": export_channel,
                "recipient": recipient,
                "file_name": file_name,
                "file_classification": file_classification,
                "export_purpose": export_purpose,
                "approval_status": approval_status,
                "approval_id": approval_id,
            }
        )


def render_policy_notes() -> None:
    render_section_title(
        "7. 승인정책 예시", "자료반출 확인 필요 항목을 분류하는 Mock 규칙 예시입니다."
    )
    st.markdown(
        """
        ```text
        보안등급이 대외비/제한자료인데 승인자가 없으면 확인 필요
        승인 완료 또는 반출 완료 상태인데 승인번호가 없으면 확인 필요
        외부메일 수신자가 개인메일 도메인이면 확인 필요
        반출 완료 후 사후점검이 완료되지 않으면 확인 필요
        반출 목적이 없으면 반려 검토
        ```
        """
    )


def render_footer() -> None:
    render_page_footer_note(
        "면접 설명 포인트: 이 페이지는 자료반출 신청부터 승인번호 확인, 반출 완료, 사후점검 대기까지 이어지는 승인관리 흐름을 Mock 데이터로 구현했습니다."
    )
    return

    st.markdown("---")
    st.markdown(
        """
        ### 면접 설명용 한 줄

        > 자료반출은 누가, 어떤 파일을, 어떤 목적으로, 어떤 승인으로,
        > 어떤 수단을 통해 반출했는지 증빙 가능해야 한다고 판단해,
        > 신청·승인·반출완료·사후점검 상태를 하나의 흐름으로 관리하도록 설계했습니다.
        """
    )


def main() -> None:
    configure_page()
    inject_global_css()
    render_sidebar_nav()
    render_header()

    df = load_export_data()
    render_metrics(df)

    filtered = render_filters(df)
    render_export_table(filtered)
    render_review_sections(filtered)
    render_charts(filtered)
    render_mock_approval_form()
    render_policy_notes()
    render_footer()


if __name__ == "__main__":
    main()
