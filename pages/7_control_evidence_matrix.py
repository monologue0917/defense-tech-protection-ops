"""
Control Evidence Matrix page.

This page maps defense technology protection control areas to Mock evidence
sources, related Streamlit pages, current status, risk level, and action items.
All rows are conceptual Mock portfolio data.
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dtpoc.config import APP_TITLE
from dtpoc.data.loader import load_control_evidence_matrix
from dtpoc.domain.labels import CONTROL_STATUS_LABELS, EVIDENCE_RISK_LABELS
from dtpoc.domain.metrics import (
    count_controls_by_risk,
    count_controls_by_status,
    safe_count,
)
from dtpoc.domain.rules import classify_control_status
from dtpoc.ui.components import (
    filter_panel,
    render_detail_grid,
    render_evidence_panel,
    render_info_panel,
    render_kpi_grid,
    render_mock_data_notice,
    render_page_header,
    render_risk_badge,
    render_section_title,
    render_sidebar_nav,
    render_status_badge,
    render_table_caption,
)
from dtpoc.ui.styles import inject_global_css

PAGE_TITLE = "Control Evidence Matrix / 통제·증빙 매트릭스"

TABLE_COLUMNS = [
    "control_id",
    "control_area",
    "control_item",
    "evidence_source",
    "related_page",
    "related_mock_data",
    "current_status",
    "risk_level",
    "action_needed",
    "owner_role",
    "review_cycle",
    "implementation_scope",
]

DATA_SOURCE_MAPPING = [
    {
        "evidence": "mock_media_inventory.csv",
        "control_area": "저장매체 관리",
        "purpose": "저장매체 발급, 회수, 미회수, 회수예정일 초과 증빙",
    },
    {
        "evidence": "mock_export_requests.csv",
        "control_area": "자료반출 승인",
        "purpose": "반출 신청, 승인번호, 승인상태, 사후점검 증빙",
    },
    {
        "evidence": "mock_laptop_export.csv",
        "control_area": "노트북/보안매체 반출 점검",
        "purpose": "반출 전후 점검, EDR 상태, 복귀점검 증빙",
    },
    {
        "evidence": "mock_dlp_logs.csv",
        "control_area": "DLP 로그 점검",
        "purpose": "외부전송, USB 쓰기, 개인메일, 승인번호 확인 증빙",
    },
    {
        "evidence": "mock_drm_logs.csv",
        "control_area": "DRM 로그 점검",
        "purpose": "DRM 해제, 권한 변경, 출력권한, 승인번호 확인 증빙",
    },
    {
        "evidence": "Monthly report",
        "control_area": "월별 보고/증빙관리",
        "purpose": "월별 점검 결과와 조치 필요사항 보고 증빙",
    },
    {
        "evidence": "dependency/security reports",
        "control_area": "품질 게이트/보안 스캔",
        "purpose": "테스트, 정적검사, 보안스캔, 라이선스, SBOM 증빙",
    },
]


def configure_page() -> None:
    st.set_page_config(
        page_title=f"{APP_TITLE} - {PAGE_TITLE}",
        layout="wide",
    )


@st.cache_data(show_spinner=False)
def load_matrix_data() -> pd.DataFrame:
    return load_control_evidence_matrix()


def add_display_columns(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    output = df.copy()
    output["status_code"] = output.apply(classify_control_status, axis=1)
    output["status_label"] = (
        output["status_code"].map(CONTROL_STATUS_LABELS).fillna(output["status_code"])
    )
    if "risk_level" in output.columns:
        output["risk_label"] = (
            output["risk_level"].map(EVIDENCE_RISK_LABELS).fillna(output["risk_level"])
        )
    return output


def filter_matrix(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    with filter_panel(
        "1. 필터", "통제영역, 상태, 위험도, 관련 화면, 키워드로 증빙 매핑을 좁혀봅니다."
    ):
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            area = st.selectbox("통제영역", ["전체", *sorted(df["control_area"].dropna().unique())])
        with col2:
            status = st.selectbox(
                "현재 상태", ["전체", *sorted(df["current_status"].dropna().unique())]
            )
        with col3:
            risk = st.selectbox("위험도", ["전체", *sorted(df["risk_level"].dropna().unique())])
        with col4:
            related_page = st.selectbox(
                "관련 화면", ["전체", *sorted(df["related_page"].dropna().unique())]
            )

        keyword = st.text_input("키워드 검색", placeholder="예: 승인번호, DLP, Destiny ECM, SBOM")

    filtered = df.copy()
    if area != "전체":
        filtered = filtered[filtered["control_area"] == area]
    if status != "전체":
        filtered = filtered[filtered["current_status"] == status]
    if risk != "전체":
        filtered = filtered[filtered["risk_level"] == risk]
    if related_page != "전체":
        filtered = filtered[
            filtered["related_page"].astype(str).str.contains(related_page, na=False)
        ]
    if keyword:
        search_columns = [
            "control_id",
            "control_area",
            "control_item",
            "control_objective",
            "evidence_source",
            "related_page",
            "related_mock_data",
            "action_needed",
            "real_world_reference",
            "implementation_scope",
            "notes",
        ]
        haystack = filtered[[c for c in search_columns if c in filtered.columns]].fillna("")
        mask = haystack.apply(
            lambda row: keyword.lower() in " ".join(row.astype(str)).lower(),
            axis=1,
        )
        filtered = filtered[mask]

    return filtered


def render_metrics(df: pd.DataFrame) -> None:
    render_section_title("2. 증빙 매핑 KPI", "통제항목 반영 상태와 위험도 분포를 요약합니다.")

    status_counts = count_controls_by_status(df)
    risk_counts = count_controls_by_risk(df)
    high_or_critical = risk_counts.get("HIGH", 0) + risk_counts.get("CRITICAL", 0)

    render_kpi_grid(
        [
            {
                "label": "전체 통제항목",
                "value": safe_count(df),
                "helper": "Evidence rows",
                "tone": "neutral",
            },
            {
                "label": "반영 완료",
                "value": status_counts.get("COVERED", 0),
                "helper": "현재 화면/데이터로 설명 가능",
                "tone": "success",
            },
            {
                "label": "개념 반영",
                "value": status_counts.get("CONCEPT_COVERED", 0),
                "helper": "직접 설치 없이 개념으로 표현",
                "tone": "neutral",
            },
            {
                "label": "확인 필요",
                "value": status_counts.get("REVIEW_REQUIRED", 0),
                "helper": "조치 또는 설명 보강 대상",
                "tone": "warning" if status_counts.get("REVIEW_REQUIRED", 0) else "success",
            },
            {
                "label": "향후 확장",
                "value": status_counts.get("FUTURE_EXTENSION", 0),
                "helper": "포트폴리오 후속 아이디어",
                "tone": "warning",
            },
            {
                "label": "High/Critical",
                "value": high_or_critical,
                "helper": "우선 확인할 위험도",
                "tone": "danger" if high_or_critical else "success",
            },
        ]
    )
    render_info_panel(
        "증빙 관점",
        "이 화면은 점검항목, 관련 Mock 데이터, 관련 화면, 현재 상태, 조치 필요사항을 연결해 감사/실태조사 대응 흐름을 설명하기 위한 매트릭스입니다.",
        tone="info",
    )


def render_main_table(df: pd.DataFrame) -> None:
    render_section_title(
        "3. Control Evidence Matrix",
        "점검항목과 증빙 데이터, 관련 화면, 위험도, 조치 필요사항을 함께 봅니다.",
    )

    if df.empty:
        st.info("조건에 맞는 통제·증빙 매핑 항목이 없습니다.")
        return

    display = add_display_columns(df)
    table_columns = [column for column in TABLE_COLUMNS if column in display.columns]
    st.markdown(
        " ".join(
            [
                render_status_badge("COVERED"),
                render_status_badge("CONCEPT_COVERED"),
                render_status_badge("REVIEW_REQUIRED"),
                render_status_badge("FUTURE_EXTENSION"),
                render_risk_badge("LOW"),
                render_risk_badge("MEDIUM"),
                render_risk_badge("HIGH"),
                render_risk_badge("CRITICAL"),
            ]
        ),
        unsafe_allow_html=True,
    )
    render_table_caption(
        "Evidence matrix",
        "통제항목, Mock 증빙 출처, 관련 화면, 현재 상태, 위험도, 조치 필요사항을 한 표에서 확인합니다.",
    )
    st.dataframe(display[table_columns], width="stretch", hide_index=True)


def render_detail_panel(df: pd.DataFrame) -> None:
    render_section_title(
        "4. 증빙 상세 패널", "선택한 통제항목의 목적, 증빙, 위험도, 조치사항을 요약합니다."
    )

    if df.empty:
        st.info("상세로 확인할 통제항목이 없습니다.")
        return

    control_ids = df["control_id"].dropna().astype(str).tolist()
    selected_id = st.selectbox("상세 확인 control_id", control_ids)
    row = df[df["control_id"].astype(str) == selected_id].iloc[0]

    status_code = classify_control_status(row)
    status_label = CONTROL_STATUS_LABELS.get(status_code, status_code)
    risk_code = str(row.get("risk_level", ""))
    risk_label = EVIDENCE_RISK_LABELS.get(risk_code, risk_code)
    st.markdown(
        f"{render_status_badge(status_code)} {render_risk_badge(risk_code)}",
        unsafe_allow_html=True,
    )
    render_detail_grid(
        [
            ("통제영역", row.get("control_area", "")),
            ("점검항목", row.get("control_item", "")),
            ("통제목표", row.get("control_objective", "")),
            ("증빙 출처", row.get("evidence_source", "")),
            ("관련 화면", row.get("related_page", "")),
            ("현재 상태", f"{status_label} ({status_code})"),
            ("위험도", f"{risk_label} ({risk_code})"),
            ("조치 필요사항", row.get("action_needed", "")),
            ("담당 역할", row.get("owner_role", "")),
            ("점검 주기", row.get("review_cycle", "")),
        ],
        columns=2,
    )

    with st.expander("구현 범위와 참고사항", expanded=True):
        st.markdown(f"**실무 참조:** {row.get('real_world_reference', '')}")
        st.markdown(f"**구현 범위:** {row.get('implementation_scope', '')}")
        st.markdown(f"**비고:** {row.get('notes', '')}")


def render_summaries(df: pd.DataFrame) -> None:
    render_section_title("5. 통제영역별 요약")

    if df.empty:
        st.info("요약할 데이터가 없습니다.")
        return

    display = add_display_columns(df)
    summary = (
        display.groupby(["control_area", "status_label"], dropna=False)
        .size()
        .reset_index(name="count")
    )
    render_table_caption(
        "통제영역 x 상태 요약",
        "통제영역별로 반영 완료, 개념 반영, 확인 필요, 향후 확장을 분리합니다.",
    )
    st.dataframe(summary, width="stretch", hide_index=True)

    render_section_title(
        "6. Mock 데이터 소스 매핑", "각 Mock CSV가 어떤 점검 증빙 역할을 하는지 정리합니다."
    )
    render_table_caption(
        "Mock evidence sources",
        "실제 내부 시스템이 아니라 포트폴리오 설명용 Mock 데이터 출처입니다.",
    )
    st.dataframe(pd.DataFrame(DATA_SOURCE_MAPPING), width="stretch", hide_index=True)


def render_safe_reference_note() -> None:
    render_section_title("7. Real-world Reference Note")
    render_info_panel(
        "Destiny ECM concept-only reference",
        "Destiny ECM is treated as a public real-world reference for document "
        "centralization concepts only. This project does not install, replicate, "
        "or claim internal knowledge of Destiny ECM.",
        tone="warning",
    )


def render_download(df: pd.DataFrame) -> None:
    render_section_title("8. 필터 결과 CSV 다운로드")
    csv_bytes = df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="필터된 Control Evidence Matrix CSV 다운로드",
        data=csv_bytes,
        file_name="filtered_control_evidence_matrix.csv",
        mime="text/csv",
    )


def render_interview_block() -> None:
    render_section_title("9. 면접 설명 포인트")
    render_evidence_panel(
        "면접 설명용 핵심 문장",
        "방산기술보호 점검항목을 Mock 증빙 데이터, 관련 화면, 현재 상태, 조치 필요사항으로 연결해 "
        "실태조사/감사 대응형 보안운영 관점을 보여주는 화면입니다. 실제 상용 보안도구나 내부 시스템을 "
        "설치하거나 복제한 것이 아니라, 저장매체, 자료반출, DLP/DRM 로그, 월별 보고, 품질 게이트 증빙이 "
        "어떻게 이어지는지 설명 가능한 형태로 정리했습니다.",
    )


def main() -> None:
    configure_page()
    inject_global_css()
    render_sidebar_nav()
    render_page_header(
        "통제·증빙 매트릭스",
        "방산기술보호 점검항목과 Mock 증빙 데이터 연결",
        icon="EVIDENCE",
        meta=["Audit evidence", "Concept-only references", "Mock CSV"],
    )
    render_mock_data_notice()

    matrix_df = load_matrix_data()
    if matrix_df.empty:
        st.info("mock_control_evidence_matrix.csv 파일이 없거나 비어 있습니다.")
        return

    filtered_df = filter_matrix(matrix_df)
    render_metrics(filtered_df)
    render_main_table(filtered_df)
    render_detail_panel(filtered_df)
    render_summaries(filtered_df)
    render_safe_reference_note()
    render_download(filtered_df)
    render_interview_block()


if __name__ == "__main__":
    main()
