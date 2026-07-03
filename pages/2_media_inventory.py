"""
2_media_inventory.py

Defense-Tech Protection Ops Center
저장매체 관리 페이지

목적:
- USB, 보안 USB, 외장하드, 노트북 저장장치의 발급·회수·미회수 현황을 관리한다.
- 회수예정일 초과, 분실신고, 발급 중 매체를 빠르게 확인한다.

주의:
- 실제 회사 데이터, 실제 장비번호, 실제 사용자 정보를 사용하지 않는다.
- 모든 데이터는 data/mock_media_inventory.csv의 Mock 데이터를 기준으로 한다.
"""

from __future__ import annotations

from datetime import date

import pandas as pd
import streamlit as st

from dtpoc.config import APP_TITLE
from dtpoc.data.loader import load_media_inventory
from dtpoc.domain.labels import MEDIA_REVIEW_LABELS, MEDIA_STATUS_LABELS, MEDIA_TYPE_LABELS
from dtpoc.domain.rules import classify_media_status
from dtpoc.ui.components import (
    filter_panel,
    render_info_panel,
    render_kpi_grid,
    render_mock_data_notice,
    render_page_footer_note,
    render_page_header,
    render_section_title,
    render_sidebar_nav,
    render_status_badge,
    render_table_caption,
)
from dtpoc.ui.styles import inject_global_css

PAGE_TITLE = "저장매체 관리"


def configure_page() -> None:
    st.set_page_config(
        page_title=f"{APP_TITLE} - {PAGE_TITLE}",
        page_icon="💾",
        layout="wide",
    )


@st.cache_data(show_spinner=False)
def load_media_data() -> pd.DataFrame:
    df = load_media_inventory()

    for col in ["issued_date", "due_date", "returned_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce").dt.date

    return df


def add_display_columns(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    output = df.copy()
    today = date.today()

    if "media_status" in output.columns:
        output["상태명"] = (
            output["media_status"].map(MEDIA_STATUS_LABELS).fillna(output["media_status"])
        )

    if "media_type" in output.columns:
        output["매체종류명"] = (
            output["media_type"].map(MEDIA_TYPE_LABELS).fillna(output["media_type"])
        )

    if "due_date" in output.columns:

        def calc_days_overdue(value: object) -> int:
            if pd.isna(value) or value == "":
                return 0
            if isinstance(value, pd.Timestamp):
                value = value.date()
            if not isinstance(value, date):
                return 0
            return max((today - value).days, 0)

        output["초과일수"] = output["due_date"].apply(calc_days_overdue)

    if {"media_status", "due_date"}.issubset(output.columns):
        output["점검필요"] = output.apply(
            lambda row: classify_review_status(row, today),
            axis=1,
        )

    return output


def classify_review_status(row: pd.Series, today: date) -> str:
    rule_code = classify_media_status(row)
    if (
        rule_code == "ACTION_REQUIRED_OVERDUE"
        and str(row.get("media_status", "")).strip() == "OVERDUE"
    ):
        return "회수 요청"
    return MEDIA_REVIEW_LABELS.get(rule_code, "확인 필요")


def render_header() -> None:
    render_page_header(
        "저장매체 관리",
        "USB, 보안 USB, 외장하드, 노트북 저장장치의 발급·회수·미회수 상태를 점검합니다.",
        icon="MEDIA",
        meta=["Inventory control", "Return tracking", "Mock ledger"],
    )
    render_mock_data_notice()


def render_metrics(df: pd.DataFrame) -> None:
    render_section_title(
        "1. 저장매체 현황 요약",
        "발급, 회수, 보관, 초과, 분실신고 상태를 운영 관점에서 확인합니다.",
    )

    if df.empty:
        st.info("mock_media_inventory.csv 파일이 없거나 비어 있습니다.")
        return

    total = len(df)
    issued = int((df["media_status"] == "ISSUED").sum()) if "media_status" in df.columns else 0
    returned = int((df["media_status"] == "RETURNED").sum()) if "media_status" in df.columns else 0
    overdue = int((df["media_status"] == "OVERDUE").sum()) if "media_status" in df.columns else 0
    lost = int((df["media_status"] == "LOST_REPORTED").sum()) if "media_status" in df.columns else 0
    in_storage = (
        int((df["media_status"] == "IN_STORAGE").sum()) if "media_status" in df.columns else 0
    )

    action_required = overdue + lost
    render_kpi_grid(
        [
            {
                "label": "전체 저장매체",
                "value": total,
                "helper": "Mock inventory rows",
                "tone": "neutral",
            },
            {"label": "발급 중", "value": issued, "helper": "현재 사용 중", "tone": "warning"},
            {
                "label": "회수 완료",
                "value": returned,
                "helper": "이력 관리 완료",
                "tone": "success",
            },
            {
                "label": "회수예정일 초과",
                "value": overdue,
                "helper": "회수 요청 대상",
                "tone": "danger" if overdue else "success",
            },
            {
                "label": "분실 신고",
                "value": lost,
                "helper": "즉시 조치 필요",
                "tone": "danger" if lost else "success",
            },
            {
                "label": "보관 중",
                "value": in_storage,
                "helper": "발급 가능 재고",
                "tone": "neutral",
            },
            {
                "label": "조치 필요",
                "value": action_required,
                "helper": "초과 + 분실",
                "tone": "danger" if action_required else "success",
            },
            {
                "label": "발급/초과 합계",
                "value": issued + overdue,
                "helper": "사용 중 추적 대상",
                "tone": "warning",
            },
        ]
    )
    render_info_panel(
        "운영 관점",
        "저장매체 관리는 발급 건수보다 회수예정일 초과, 분실신고, 사용 중 이력의 추적 가능성이 중요합니다.",
        tone="info",
    )


def render_filters(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    with filter_panel("2. 필터", "매체 종류, 상태, 부서, 키워드로 관리대장을 좁혀봅니다."):
        col1, col2, col3 = st.columns(3)

        with col1:
            media_type_options = (
                sorted(df["media_type"].dropna().astype(str).unique().tolist())
                if "media_type" in df.columns
                else []
            )
            selected_media_types = st.multiselect(
                "매체 종류",
                options=media_type_options,
                default=media_type_options,
                format_func=lambda value: MEDIA_TYPE_LABELS.get(value, value),
            )

        with col2:
            status_options = (
                sorted(df["media_status"].dropna().astype(str).unique().tolist())
                if "media_status" in df.columns
                else []
            )
            selected_statuses = st.multiselect(
                "상태",
                options=status_options,
                default=status_options,
                format_func=lambda value: MEDIA_STATUS_LABELS.get(value, value),
            )

        with col3:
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

        keyword = st.text_input("검색어", placeholder="관리번호, 사용자, 시리얼번호, 사용목적 검색")

    filtered = df.copy()

    if selected_media_types and "media_type" in filtered.columns:
        filtered = filtered[filtered["media_type"].astype(str).isin(selected_media_types)]

    if selected_statuses and "media_status" in filtered.columns:
        filtered = filtered[filtered["media_status"].astype(str).isin(selected_statuses)]

    if selected_departments and "department_name" in filtered.columns:
        filtered = filtered[filtered["department_name"].astype(str).isin(selected_departments)]

    if keyword:
        keyword_lower = keyword.lower()
        search_columns = [
            "media_id",
            "media_type",
            "serial_number",
            "assigned_user_name",
            "department_name",
            "purpose",
            "approver_name",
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


def render_inventory_table(df: pd.DataFrame) -> None:
    render_section_title(
        "3. 저장매체 관리대장", "저장매체 발급·회수 이력과 점검 필요 상태를 확인합니다."
    )

    if df.empty:
        st.info("표시할 저장매체 데이터가 없습니다.")
        return

    display_df = add_display_columns(df)
    st.markdown(
        " ".join(
            [
                render_status_badge("IN_STORAGE"),
                render_status_badge("ISSUED"),
                render_status_badge("RETURNED"),
                render_status_badge("OVERDUE"),
                render_status_badge("LOST_REPORTED"),
            ]
        ),
        unsafe_allow_html=True,
    )

    columns = [
        "media_id",
        "매체종류명",
        "serial_number",
        "assigned_user_name",
        "department_name",
        "issued_date",
        "due_date",
        "returned_date",
        "purpose",
        "approver_name",
        "상태명",
        "초과일수",
        "점검필요",
        "notes",
    ]
    existing = [col for col in columns if col in display_df.columns]

    render_table_caption(
        "Media inventory ledger", "필터 결과 기준 저장매체 발급·회수 관리대장입니다."
    )
    st.dataframe(
        display_df[existing],
        width="stretch",
        hide_index=True,
    )

    csv = display_df.to_csv(index=False, encoding="utf-8-sig")
    st.download_button(
        label="CSV 다운로드",
        data=csv,
        file_name="media_inventory_filtered.csv",
        mime="text/csv",
    )


def render_review_sections(df: pd.DataFrame) -> None:
    render_section_title(
        "4. 조치 필요 저장매체", "회수예정일 초과, 분실신고, 발급 중 매체를 분리해 확인합니다."
    )

    if df.empty:
        st.info("저장매체 데이터가 없습니다.")
        return

    tab1, tab2, tab3 = st.tabs(["회수예정일 초과", "분실 신고", "발급 중"])

    with tab1:
        overdue_df = (
            df[df["media_status"].fillna("") == "OVERDUE"]
            if "media_status" in df.columns
            else pd.DataFrame()
        )
        render_small_table(overdue_df, "회수예정일 초과 매체가 없습니다.")

    with tab2:
        lost_df = (
            df[df["media_status"].fillna("") == "LOST_REPORTED"]
            if "media_status" in df.columns
            else pd.DataFrame()
        )
        render_small_table(lost_df, "분실신고 매체가 없습니다.")

    with tab3:
        issued_df = (
            df[df["media_status"].fillna("") == "ISSUED"]
            if "media_status" in df.columns
            else pd.DataFrame()
        )
        render_small_table(issued_df, "발급 중 매체가 없습니다.")


def render_small_table(df: pd.DataFrame, empty_message: str) -> None:
    if df.empty:
        st.info(empty_message)
        return

    display_df = add_display_columns(df)
    columns = [
        "media_id",
        "매체종류명",
        "assigned_user_name",
        "department_name",
        "issued_date",
        "due_date",
        "returned_date",
        "상태명",
        "초과일수",
        "점검필요",
        "notes",
    ]
    existing = [col for col in columns if col in display_df.columns]

    render_table_caption("Media review queue", "선택한 조치 필요 조건에 해당하는 저장매체입니다.")
    st.dataframe(
        display_df[existing],
        width="stretch",
        hide_index=True,
    )


def render_charts(df: pd.DataFrame) -> None:
    render_section_title("5. 저장매체 집계", "매체 종류, 상태, 부서 기준으로 현황을 집계합니다.")

    if df.empty:
        st.info("집계할 저장매체 데이터가 없습니다.")
        return

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 매체 종류별 현황")
        if "media_type" in df.columns:
            media_counts = (
                df["media_type"]
                .map(MEDIA_TYPE_LABELS)
                .fillna(df["media_type"])
                .value_counts()
                .reset_index()
            )
            media_counts.columns = ["매체종류", "건수"]
            st.bar_chart(media_counts, x="매체종류", y="건수")

    with col2:
        st.markdown("### 상태별 현황")
        if "media_status" in df.columns:
            status_counts = (
                df["media_status"]
                .map(MEDIA_STATUS_LABELS)
                .fillna(df["media_status"])
                .value_counts()
                .reset_index()
            )
            status_counts.columns = ["상태", "건수"]
            st.bar_chart(status_counts, x="상태", y="건수")

    st.markdown("### 부서별 발급/보유 현황")
    if {"department_name", "media_status"}.issubset(df.columns):
        dept_df = df[df["department_name"].fillna("").astype(str).str.strip() != ""].copy()
        if dept_df.empty:
            st.info("부서별 집계 데이터가 없습니다.")
        else:
            summary = (
                dept_df.groupby(["department_name", "media_status"])
                .size()
                .reset_index(name="count")
                .pivot_table(
                    index="department_name",
                    columns="media_status",
                    values="count",
                    fill_value=0,
                    aggfunc="sum",
                )
                .reset_index()
            )
            summary = summary.rename(columns=MEDIA_STATUS_LABELS)
            render_table_caption("Department inventory summary", "부서별 저장매체 상태 분포입니다.")
            st.dataframe(summary, width="stretch", hide_index=True)


def render_mock_input_form() -> None:
    render_section_title(
        "6. 신규 저장매체 등록 Mock", "실제 CSV를 수정하지 않는 화면 시연용 입력폼입니다."
    )

    st.caption(
        "이 입력폼은 실제 CSV 파일을 수정하지 않는 시연용입니다. 입력값은 화면에서만 확인합니다."
    )

    with st.form("mock_media_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            media_id = st.text_input("관리번호", value="MED-2026-NEW")
            media_type = st.selectbox(
                "매체종류",
                options=list(MEDIA_TYPE_LABELS.keys()),
                format_func=lambda value: MEDIA_TYPE_LABELS.get(value, value),
            )

        with col2:
            assigned_user_name = st.text_input("사용자", value="가상사용자")
            department_name = st.text_input("부서", value="가상부서")

        with col3:
            issued_date = st.date_input("발급일")
            due_date = st.date_input("회수예정일")

        purpose = st.text_area("사용 목적", value="Mock 저장매체 발급 목적")
        submitted = st.form_submit_button("등록 시연")

    if submitted:
        st.success("Mock 저장매체 등록 입력값이 생성되었습니다. 실제 파일에는 저장하지 않았습니다.")
        st.json(
            {
                "media_id": media_id,
                "media_type": media_type,
                "assigned_user_name": assigned_user_name,
                "department_name": department_name,
                "issued_date": str(issued_date),
                "due_date": str(due_date),
                "purpose": purpose,
                "media_status": "ISSUED",
            }
        )


def render_footer() -> None:
    render_page_footer_note(
        "면접 설명 포인트: 저장매체는 발급보다 회수와 이력관리가 중요하다고 판단해 사용자, 부서, 승인자, 회수예정일, 상태값 기준으로 미회수 및 초과 건을 빠르게 확인하도록 설계했습니다."
    )


def main() -> None:
    configure_page()
    inject_global_css()
    render_sidebar_nav()
    render_header()

    df = load_media_data()
    render_metrics(df)

    filtered = render_filters(df)
    render_inventory_table(filtered)
    render_review_sections(filtered)
    render_charts(filtered)
    render_mock_input_form()
    render_footer()


if __name__ == "__main__":
    main()
