"""
6_laptop_export_check.py

Defense-Tech Protection Ops Center
노트북/보안매체 반출 점검 페이지

목적:
- 노트북, 보안 USB, 외장하드 등 반출 점검 이력을 관리한다.
- 보안자료 포함 여부, DRM 해제 요청 여부, 저장매체 연결 이력, EDR 상태,
  복귀 후 점검 상태를 기준으로 확인필요 건을 식별한다.

주의:
- 실제 회사 데이터, 실제 장비번호, 실제 사용자 정보, 실제 보안로그를 사용하지 않는다.
- 모든 데이터는 data/mock_laptop_export.csv의 Mock 데이터를 기준으로 한다.
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dtpoc.config import APP_TITLE
from dtpoc.data.loader import load_laptop_export
from dtpoc.domain.labels import (
    CHECK_RESULT_LABELS,
    DEVICE_TYPE_LABELS,
    EDR_STATUS_LABELS,
    LAPTOP_REVIEW_LABELS,
    POST_CHECK_LABELS,
    RISK_LABELS,
)
from dtpoc.domain.rules import classify_laptop_export_check
from dtpoc.ui.components import (
    filter_panel,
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
    render_workflow_steps,
)
from dtpoc.ui.styles import inject_global_css

PAGE_TITLE = "노트북/보안매체 반출 점검"


def configure_page() -> None:
    st.set_page_config(
        page_title=f"{APP_TITLE} - {PAGE_TITLE}",
        page_icon="💻",
        layout="wide",
    )


@st.cache_data(show_spinner=False)
def load_laptop_export_data() -> pd.DataFrame:
    df = load_laptop_export()

    for col in ["export_date", "expected_return_date", "actual_return_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce").dt.date

    for col in ["contains_sensitive_data", "drm_decryption_requested", "external_storage_history"]:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype(str)
                .str.lower()
                .map(
                    {
                        "true": True,
                        "false": False,
                        "1": True,
                        "0": False,
                        "yes": True,
                        "no": False,
                    }
                )
                .fillna(False)
            )

    return df


def classify_check_row(row: pd.Series) -> str:
    return LAPTOP_REVIEW_LABELS.get(classify_laptop_export_check(row), "확인 필요")


def add_display_columns(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    output = df.copy()

    if "device_type" in output.columns:
        output["장비종류명"] = (
            output["device_type"].map(DEVICE_TYPE_LABELS).fillna(output["device_type"])
        )

    if "check_result" in output.columns:
        output["점검결과명"] = (
            output["check_result"].map(CHECK_RESULT_LABELS).fillna(output["check_result"])
        )

    if "post_check_status" in output.columns:
        output["사후점검명"] = (
            output["post_check_status"].map(POST_CHECK_LABELS).fillna(output["post_check_status"])
        )

    if "edr_status" in output.columns:
        output["EDR상태명"] = (
            output["edr_status"].map(EDR_STATUS_LABELS).fillna(output["edr_status"])
        )

    if "risk_level" in output.columns:
        output["위험도명"] = output["risk_level"].map(RISK_LABELS).fillna(output["risk_level"])

    output["확인결과"] = output.apply(classify_check_row, axis=1)

    return output


def render_header() -> None:
    render_page_header(
        "노트북/보안매체 반출 점검",
        "반출 승인, 보안자료 포함 여부, DRM 해제 요청, 저장매체 이력, EDR 상태, 복귀점검을 함께 확인합니다.",
        icon="EXPORT CHECK",
        meta=["Device export check", "EDR/DRM signals", "Return review"],
    )
    render_mock_data_notice()


def render_metrics(df: pd.DataFrame) -> None:
    render_section_title(
        "1. 반출 점검 현황 요약",
        "반출 전 승인과 반출 후 복귀점검을 하나의 점검 흐름으로 확인합니다.",
    )
    render_workflow_steps(
        [
            {
                "title": "반출 신청",
                "body": "반출자, 장비, 목적, 복귀예정일을 확인합니다.",
                "tone": "neutral",
            },
            {
                "title": "보안상태 확인",
                "body": "보안자료, DRM 해제 요청, EDR 상태를 점검합니다.",
                "tone": "warning",
            },
            {
                "title": "반출 판단",
                "body": "반출 가능, 추가 검토, 반출 불가를 구분합니다.",
                "tone": "success",
            },
            {
                "title": "복귀점검",
                "body": "실제 복귀일과 사후점검 상태를 증빙으로 남깁니다.",
                "tone": "report",
            },
        ],
        columns=4,
    )

    if df.empty:
        st.info("mock_laptop_export.csv 파일이 없거나 비어 있습니다.")
        return

    display_df = add_display_columns(df)

    total = len(display_df)
    allowed = (
        int((display_df["check_result"] == "EXPORT_ALLOWED").sum())
        if "check_result" in display_df.columns
        else 0
    )
    review = (
        int((display_df["check_result"] == "ADDITIONAL_REVIEW").sum())
        if "check_result" in display_df.columns
        else 0
    )
    denied = (
        int((display_df["check_result"] == "EXPORT_DENIED").sum())
        if "check_result" in display_df.columns
        else 0
    )
    post_required = (
        int((display_df["check_result"] == "POST_CHECK_REQUIRED").sum())
        if "check_result" in display_df.columns
        else 0
    )
    post_pending = (
        int((display_df["post_check_status"] == "PENDING").sum())
        if "post_check_status" in display_df.columns
        else 0
    )
    edr_warning = (
        int(display_df["edr_status"].fillna("").isin(["WARNING", "ERROR"]).sum())
        if "edr_status" in display_df.columns
        else 0
    )
    sensitive = (
        int(display_df["contains_sensitive_data"].sum())
        if "contains_sensitive_data" in display_df.columns
        else 0
    )
    drm_requested = (
        int(display_df["drm_decryption_requested"].sum())
        if "drm_decryption_requested" in display_df.columns
        else 0
    )

    render_kpi_grid(
        [
            {
                "label": "전체 점검",
                "value": total,
                "helper": "Mock export checks",
                "tone": "neutral",
            },
            {"label": "반출 가능", "value": allowed, "helper": "승인 가능 상태", "tone": "success"},
            {
                "label": "추가 검토",
                "value": review,
                "helper": "보안자료/DRM/EDR 확인",
                "tone": "warning" if review else "success",
            },
            {
                "label": "반출 불가",
                "value": denied,
                "helper": "정책상 제한",
                "tone": "danger" if denied else "success",
            },
            {
                "label": "복귀점검 필요",
                "value": post_required,
                "helper": "반출 이후 확인 대상",
                "tone": "warning" if post_required else "success",
            },
            {
                "label": "사후점검 대기",
                "value": post_pending,
                "helper": "증빙 추적 필요",
                "tone": "warning" if post_pending else "success",
            },
            {
                "label": "EDR 경고/오류",
                "value": edr_warning,
                "helper": "반출 전 보안상태 확인",
                "tone": "danger" if edr_warning else "success",
            },
            {
                "label": "DRM 해제 요청",
                "value": drm_requested,
                "helper": "승인 이력 대조 대상",
                "tone": "warning" if drm_requested else "success",
            },
        ]
    )
    render_info_panel(
        "점검 관점",
        f"보안자료 포함 {sensitive}건, DRM 해제 요청 {drm_requested}건은 승인 이력과 복귀점검 증빙까지 함께 확인해야 합니다.",
        tone="info",
    )

    with st.expander("지표 해석 기준"):
        st.markdown(
            """
            - **추가 검토**: 보안자료 포함, DRM 해제 요청, EDR 경고 등으로 추가 확인이 필요한 건
            - **복귀점검 필요**: 장비 반출 후 복귀 및 사후점검 확인이 필요한 건
            - **EDR 경고/오류**: 노트북 반출 전 보안상태 확인이 필요한 건
            - **DRM 해제 요청**: 문서 보호 상태 변경과 연결될 수 있어 승인 이력 확인이 필요한 건
            """
        )


def render_filters(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    with filter_panel(
        "2. 필터", "장비종류, 점검결과, 사후점검, 부서, 키워드로 점검대장을 좁혀봅니다."
    ):
        col1, col2, col3 = st.columns(3)

        with col1:
            device_options = (
                sorted(df["device_type"].dropna().astype(str).unique().tolist())
                if "device_type" in df.columns
                else []
            )
            selected_devices = st.multiselect(
                "장비종류",
                options=device_options,
                default=device_options,
                format_func=lambda value: DEVICE_TYPE_LABELS.get(value, value),
            )

        with col2:
            result_options = (
                sorted(df["check_result"].dropna().astype(str).unique().tolist())
                if "check_result" in df.columns
                else []
            )
            selected_results = st.multiselect(
                "점검결과",
                options=result_options,
                default=result_options,
                format_func=lambda value: CHECK_RESULT_LABELS.get(value, value),
            )

        with col3:
            post_options = (
                sorted(df["post_check_status"].dropna().astype(str).unique().tolist())
                if "post_check_status" in df.columns
                else []
            )
            selected_posts = st.multiselect(
                "사후점검",
                options=post_options,
                default=post_options,
                format_func=lambda value: POST_CHECK_LABELS.get(value, value),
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
            "검색어", placeholder="점검번호, 사용자, 장비번호, 반출목적, 승인자 검색"
        )

    filtered = df.copy()

    if selected_devices and "device_type" in filtered.columns:
        filtered = filtered[filtered["device_type"].astype(str).isin(selected_devices)]

    if selected_results and "check_result" in filtered.columns:
        filtered = filtered[filtered["check_result"].astype(str).isin(selected_results)]

    if selected_posts and "post_check_status" in filtered.columns:
        filtered = filtered[filtered["post_check_status"].astype(str).isin(selected_posts)]

    if selected_departments and "department_name" in filtered.columns:
        filtered = filtered[filtered["department_name"].astype(str).isin(selected_departments)]

    if keyword:
        keyword_lower = keyword.lower()
        search_columns = [
            "check_id",
            "requester_name",
            "department_name",
            "device_id",
            "device_type",
            "export_purpose",
            "approver_name",
            "check_result",
            "post_check_status",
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


def render_check_table(df: pd.DataFrame) -> None:
    render_section_title("3. 반출 점검대장", "반출 전후 점검 항목과 위험도를 함께 확인합니다.")

    if df.empty:
        st.info("표시할 반출 점검 데이터가 없습니다.")
        return

    display_df = add_display_columns(df)
    st.markdown(
        " ".join(
            [
                render_status_badge("EXPORT_ALLOWED"),
                render_status_badge("ADDITIONAL_REVIEW"),
                render_status_badge("POST_CHECK_REQUIRED"),
                render_status_badge("EXPORT_DENIED"),
                render_risk_badge("LOW"),
                render_risk_badge("MEDIUM"),
                render_risk_badge("HIGH"),
            ]
        ),
        unsafe_allow_html=True,
    )

    columns = [
        "check_id",
        "requester_name",
        "department_name",
        "device_id",
        "장비종류명",
        "export_purpose",
        "export_date",
        "expected_return_date",
        "actual_return_date",
        "contains_sensitive_data",
        "drm_decryption_requested",
        "external_storage_history",
        "EDR상태명",
        "approver_name",
        "점검결과명",
        "사후점검명",
        "위험도명",
        "확인결과",
        "notes",
    ]
    existing = [col for col in columns if col in display_df.columns]

    render_table_caption(
        "Laptop and secure media export ledger", "필터 결과 기준 반출 전후 점검대장입니다."
    )
    st.dataframe(
        display_df[existing],
        width="stretch",
        hide_index=True,
    )

    st.download_button(
        label="CSV 다운로드",
        data=display_df.to_csv(index=False, encoding="utf-8-sig"),
        file_name="laptop_export_check_filtered.csv",
        mime="text/csv",
    )


def render_review_sections(df: pd.DataFrame) -> None:
    render_section_title(
        "4. 확인 필요 반출 점검", "추가 검토, 복귀점검, EDR, DRM, 반출 불가 항목을 탭으로 나눕니다."
    )

    if df.empty:
        st.info("반출 점검 데이터가 없습니다.")
        return

    display_df = add_display_columns(df)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "추가 검토",
            "복귀점검 필요",
            "EDR 확인",
            "DRM 해제 요청",
            "반출 불가",
        ]
    )

    with tab1:
        target = display_df[
            display_df["확인결과"].isin(
                ["추가 검토", "보안자료/DRM 추가검토", "보안자료 및 저장매체 이력 확인"]
            )
        ]
        render_small_table(target, "추가 검토 대상이 없습니다.")

    with tab2:
        target = display_df[
            display_df["확인결과"].isin(["복귀점검 필요", "사후점검 대기", "복귀예정일 초과"])
        ]
        render_small_table(target, "복귀점검 필요 대상이 없습니다.")

    with tab3:
        target = display_df[display_df["확인결과"].isin(["EDR 상태 확인"])]
        render_small_table(target, "EDR 상태 확인 대상이 없습니다.")

    with tab4:
        target = (
            display_df[display_df["drm_decryption_requested"]]
            if "drm_decryption_requested" in display_df.columns
            else pd.DataFrame()
        )
        render_small_table(target, "DRM 해제 요청 건이 없습니다.")

    with tab5:
        target = (
            display_df[display_df["check_result"].fillna("") == "EXPORT_DENIED"]
            if "check_result" in display_df.columns
            else pd.DataFrame()
        )
        render_small_table(target, "반출 불가 건이 없습니다.")


def render_small_table(df: pd.DataFrame, empty_message: str) -> None:
    if df.empty:
        st.info(empty_message)
        return

    columns = [
        "check_id",
        "requester_name",
        "department_name",
        "device_id",
        "장비종류명",
        "export_purpose",
        "expected_return_date",
        "actual_return_date",
        "contains_sensitive_data",
        "drm_decryption_requested",
        "external_storage_history",
        "EDR상태명",
        "approver_name",
        "점검결과명",
        "사후점검명",
        "위험도명",
        "확인결과",
        "notes",
    ]
    existing = [col for col in columns if col in df.columns]
    render_table_caption(
        "Export check review queue", "선택한 확인 필요 조건에 해당하는 반출 점검 건입니다."
    )
    st.dataframe(df[existing], width="stretch", hide_index=True)


def render_charts(df: pd.DataFrame) -> None:
    render_section_title(
        "5. 반출 점검 집계", "장비종류, 점검결과, EDR 상태, 확인결과 기준으로 현황을 봅니다."
    )

    if df.empty:
        st.info("집계할 반출 점검 데이터가 없습니다.")
        return

    display_df = add_display_columns(df)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 장비종류별 현황")
        if "장비종류명" in display_df.columns:
            counts = display_df["장비종류명"].value_counts().reset_index()
            counts.columns = ["장비종류", "건수"]
            st.bar_chart(counts, x="장비종류", y="건수")

    with col2:
        st.markdown("### 점검결과별 현황")
        if "점검결과명" in display_df.columns:
            counts = display_df["점검결과명"].value_counts().reset_index()
            counts.columns = ["점검결과", "건수"]
            st.bar_chart(counts, x="점검결과", y="건수")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("### EDR 상태별 현황")
        if "EDR상태명" in display_df.columns:
            counts = display_df["EDR상태명"].value_counts().reset_index()
            counts.columns = ["EDR상태", "건수"]
            st.bar_chart(counts, x="EDR상태", y="건수")

    with col4:
        st.markdown("### 확인결과별 현황")
        if "확인결과" in display_df.columns:
            counts = display_df["확인결과"].value_counts().reset_index()
            counts.columns = ["확인결과", "건수"]
            st.bar_chart(counts, x="확인결과", y="건수")


def render_mock_form() -> None:
    render_section_title(
        "6. 신규 반출 점검 Mock", "실제 CSV를 수정하지 않는 화면 시연용 입력폼입니다."
    )

    st.caption(
        "이 입력폼은 실제 CSV 파일을 수정하지 않는 시연용입니다. 입력값은 화면에서만 확인합니다."
    )

    with st.form("mock_laptop_export_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            check_id = st.text_input("점검번호", value="CHK-2026-NEW")
            requester_name = st.text_input("반출자", value="가상사용자")
            department_name = st.text_input("부서", value="가상부서")

        with col2:
            device_id = st.text_input("장비번호", value="LAP-2026-NEW")
            device_type = st.selectbox(
                "장비종류",
                options=list(DEVICE_TYPE_LABELS.keys()),
                format_func=lambda value: DEVICE_TYPE_LABELS.get(value, value),
            )
            edr_status = st.selectbox(
                "EDR 상태",
                options=list(EDR_STATUS_LABELS.keys()),
                format_func=lambda value: EDR_STATUS_LABELS.get(value, value),
            )

        with col3:
            export_date = st.date_input("반출일")
            expected_return_date = st.date_input("복귀예정일")
            approver_name = st.text_input("승인자", value="김승인")

        export_purpose = st.text_area("반출 목적", value="외부 회의 Mock")
        contains_sensitive_data = st.checkbox("보안자료 포함", value=False)
        drm_decryption_requested = st.checkbox("DRM 해제 요청", value=False)
        external_storage_history = st.checkbox("저장매체 연결 이력", value=False)

        submitted = st.form_submit_button("반출 점검 등록 시연")

    if submitted:
        result = (
            "ADDITIONAL_REVIEW"
            if contains_sensitive_data
            or drm_decryption_requested
            or edr_status in {"WARNING", "ERROR"}
            else "EXPORT_ALLOWED"
        )
        st.success("Mock 반출 점검 입력값이 생성되었습니다. 실제 파일에는 저장하지 않았습니다.")
        st.json(
            {
                "check_id": check_id,
                "requester_name": requester_name,
                "department_name": department_name,
                "device_id": device_id,
                "device_type": device_type,
                "export_purpose": export_purpose,
                "export_date": str(export_date),
                "expected_return_date": str(expected_return_date),
                "contains_sensitive_data": contains_sensitive_data,
                "drm_decryption_requested": drm_decryption_requested,
                "external_storage_history": external_storage_history,
                "edr_status": edr_status,
                "approver_name": approver_name,
                "check_result": result,
            }
        )


def render_policy_notes() -> None:
    render_section_title("7. 점검 기준 예시", "반출 가능 여부를 판단하는 Mock 규칙 예시입니다.")

    st.markdown(
        """
        ```text
        보안자료 포함 + 승인자 없음 → 추가 검토
        DRM 해제 요청 + 승인 이력 없음 → 확인 필요
        EDR 상태 WARNING/ERROR → 반출 제한 또는 추가 검토
        복귀예정일 초과 + 실제 복귀일 없음 → 복귀점검 필요
        저장매체 연결 이력 있음 + 보안자료 포함 → 확인 필요
        반출 불가 상태 → 사후점검 대상 아님
        ```
        """
    )


def render_footer() -> None:
    render_page_footer_note(
        "면접 설명 포인트: 노트북과 보안매체 반출은 반출 전 승인뿐 아니라 보안자료 포함 여부, DRM 해제 요청, 저장매체 연결 이력, EDR 상태, 복귀 후 점검까지 이어져야 한다고 판단해 하나의 점검 화면으로 설계했습니다."
    )


def main() -> None:
    configure_page()
    inject_global_css()
    render_sidebar_nav()
    render_header()

    df = load_laptop_export_data()
    render_metrics(df)

    filtered = render_filters(df)
    render_check_table(filtered)
    render_review_sections(filtered)
    render_charts(filtered)
    render_mock_form()
    render_policy_notes()
    render_footer()


if __name__ == "__main__":
    main()
