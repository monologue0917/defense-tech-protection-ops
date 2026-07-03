"""
Defense-Tech Protection Ops Center

로컬 실행형 Streamlit 보안운영 대시보드 메인 파일.

목적:
- 방산기술보호 직무의 저장매체 관리, 자료반출 승인,
  DLP/DRM Mock 로그 점검, 월별 보안점검 보고 업무 흐름을
  가상 데이터 기반으로 시연한다.

주의:
- 실제 회사 데이터, 실제 방산자료, 실제 보안로그를 사용하지 않는다.
- 모든 데이터는 Mock CSV 기준으로 설계한다.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
import streamlit as st

from dtpoc.config import APP_SUBTITLE, APP_TITLE, DATA_DIR
from dtpoc.data.loader import (
    load_csv,
    load_dlp_logs,
    load_drm_logs,
    load_export_requests,
    load_media_inventory,
)
from dtpoc.domain.metrics import count_blank, count_in, safe_count
from dtpoc.ui.components import (
    render_info_panel,
    render_kpi_grid,
    render_mock_data_notice,
    render_page_footer_note,
    render_page_header,
    render_section_title,
)
from dtpoc.ui.styles import inject_global_css

count_rows = safe_count


@dataclass(frozen=True)
class DataFile:
    filename: str
    label: str
    description: str


DATA_FILES: tuple[DataFile, ...] = (
    DataFile(
        "mock_media_inventory.csv",
        "저장매체 관리대장",
        "USB, 보안 USB, 외장하드, 노트북 저장장치 발급·회수 현황",
    ),
    DataFile(
        "mock_export_requests.csv",
        "자료반출 신청·승인 대장",
        "자료반출 신청, 승인번호, 반출수단, 보안등급, 사후점검 상태",
    ),
    DataFile(
        "mock_dlp_logs.csv",
        "DLP Mock 로그",
        "외부메일, USB 쓰기, 파일전송, 출력, 대량 반출 이벤트",
    ),
    DataFile(
        "mock_drm_logs.csv",
        "DRM Mock 로그",
        "DRM 해제, 권한 변경, 출력 권한 부여 이벤트",
    ),
    DataFile(
        "mock_control_evidence_matrix.csv",
        "Control Evidence Matrix",
        "통제영역, 증빙데이터, 관련화면, 현재상태, 위험도, 조치 필요사항 매핑",
    ),
)


def configure_page() -> None:
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def count_where(df: pd.DataFrame, column: str, values: list[str]) -> int:
    return count_in(df, column, values)


def count_missing(df: pd.DataFrame, column: str) -> int:
    return count_blank(df, column)


def render_sidebar() -> None:
    st.sidebar.title("🛡️ DTPOC")
    st.sidebar.caption("Defense-Tech Protection Ops Center")

    st.sidebar.markdown("---")
    st.sidebar.markdown("### 화면 구성")
    st.sidebar.markdown(
        """
        - 대시보드
        - 저장매체 관리
        - 노트북/보안매체 반출 점검
        - 자료반출 신청·승인
        - DLP/DRM 로그 점검
        - 월별 보고서
        - 통제·증빙 매트릭스
        """
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown("### 데이터 원칙")
    st.sidebar.info(
        "본 프로젝트는 실제 회사 데이터가 아닌 가상 Mock 데이터를 사용합니다."
    )


def render_header() -> None:
    render_page_header(
        APP_TITLE,
        f"{APP_SUBTITLE} 저장매체, 자료반출, DLP/DRM Mock 로그, 보고서, 증빙 매핑을 한 번에 시연합니다.",
        icon="HOME",
    )
    render_mock_data_notice()


def render_project_summary() -> None:
    render_section_title(
        "1. 프로젝트 개요",
        "방산기술보호 보안운영 업무 흐름을 Mock 데이터 기반 로컬 포트폴리오로 구현했습니다.",
    )
    st.markdown(
        """
        이 프로젝트는 저장매체 발급·회수, 자료반출 승인, 노트북/보안매체 반출 점검,
        DLP/DRM Mock 로그 검토, 월별 보안점검 보고, 통제·증빙 매핑을 하나의
        로컬 Streamlit 앱으로 연결한 Job-Ready Portfolio v1.0입니다.
        """
    )
    render_info_panel(
        "면접용 핵심 메시지",
        "실제 제품이나 내부 시스템을 복제한 것이 아니라, 방산기술보호 운영 업무에서 승인, 통제, 로그, 증빙, 보고가 어떻게 이어지는지 설명 가능한 형태로 재구성했습니다.",
        tone="info",
    )


def render_feature_cards() -> None:
    render_section_title("2. 주요 기능", "면접 시연에서 바로 설명할 수 있는 업무 흐름 단위입니다.")

    features = [
        ("저장매체 관리", "발급, 회수, 미회수, 회수예정일 초과 매체를 관리합니다."),
        ("자료반출 승인", "승인번호, 반출수단, 수신처, 사후점검 상태를 확인합니다."),
        ("반출 점검", "노트북/보안매체 반출 전후 보안 점검 흐름을 보여줍니다."),
        ("DLP/DRM 로그 검토", "개인메일, USB 쓰기, DRM 해제, 승인번호 누락을 Mock 로그로 점검합니다."),
        ("월별 보고서", "운영 지표와 확인 필요 항목을 Markdown 보고서로 생성합니다."),
        ("통제·증빙 매트릭스", "점검항목과 Mock 증빙 데이터, 관련 화면, 조치 필요사항을 연결합니다."),
    ]

    for row_start in range(0, len(features), 3):
        columns = st.columns(3)
        for column, (title, body) in zip(columns, features[row_start : row_start + 3], strict=False):
            with column:
                render_info_panel(title, body, tone="info")


def render_file_status() -> None:
    render_section_title("3. Mock 데이터 파일 상태", "현재 앱이 참조하는 Mock CSV 파일의 존재 여부입니다.")

    rows: list[dict[str, str]] = []
    for data_file in DATA_FILES:
        path = DATA_DIR / data_file.filename
        rows.append(
            {
                "파일": data_file.filename,
                "구분": data_file.label,
                "설명": data_file.description,
                "상태": "존재" if path.exists() else "아직 없음",
            }
        )

    status_df = pd.DataFrame(rows)
    st.dataframe(status_df, width="stretch", hide_index=True)


def render_dashboard_preview() -> None:
    render_section_title("4. 운영 현황 빠른 요약", "전체 페이지로 이동하기 전 핵심 Mock 지표를 확인합니다.")

    media_df = load_media_inventory()
    export_df = load_export_requests()
    dlp_df = load_dlp_logs()
    drm_df = load_drm_logs()

    dlp_review_required = count_where(dlp_df, "status", ["REVIEW_REQUIRED", "RISK"])
    drm_missing_approval = count_missing(drm_df, "approval_id")
    render_kpi_grid(
        [
            {"label": "저장매체 전체", "value": count_rows(media_df), "helper": "Mock inventory rows", "tone": "neutral"},
            {
                "label": "미회수/초과 매체",
                "value": count_where(media_df, "media_status", ["ISSUED", "OVERDUE"]),
                "helper": "발급 중 또는 회수예정일 초과",
                "tone": "warning",
            },
            {"label": "자료반출 신청", "value": count_rows(export_df), "helper": "Mock export requests", "tone": "neutral"},
            {
                "label": "승인 대기/검토",
                "value": count_where(export_df, "approval_status", ["REQUESTED", "UNDER_REVIEW"]),
                "helper": "승인 워크플로우 확인 대상",
                "tone": "warning",
            },
            {"label": "DLP 이벤트", "value": count_rows(dlp_df), "helper": "Mock DLP logs", "tone": "neutral"},
            {
                "label": "DLP 확인필요",
                "value": dlp_review_required,
                "helper": "REVIEW_REQUIRED/RISK",
                "tone": "danger" if dlp_review_required else "success",
            },
            {"label": "DRM 이벤트", "value": count_rows(drm_df), "helper": "Mock DRM logs", "tone": "neutral"},
            {
                "label": "DRM 승인번호 누락",
                "value": drm_missing_approval,
                "helper": "approval_id blank",
                "tone": "danger" if drm_missing_approval else "success",
            },
        ]
    )

    if media_df.empty and export_df.empty and dlp_df.empty and drm_df.empty:
        st.info(
            "아직 Mock CSV 데이터가 없습니다. 다음 단계에서 data/ 폴더의 "
            "mock_media_inventory.csv, mock_export_requests.csv, "
            "mock_dlp_logs.csv, mock_drm_logs.csv 파일을 생성하면 "
            "대시보드가 자동으로 채워집니다."
        )


def render_sample_tables() -> None:
    render_section_title("5. 데이터 미리보기", "각 Mock CSV의 일부 행을 빠르게 확인합니다.")

    tabs = st.tabs(
        [
            "저장매체",
            "자료반출",
            "DLP 로그",
            "DRM 로그",
            "통제·증빙",
        ]
    )

    file_names = [
        "mock_media_inventory.csv",
        "mock_export_requests.csv",
        "mock_dlp_logs.csv",
        "mock_drm_logs.csv",
        "mock_control_evidence_matrix.csv",
    ]

    for tab, file_name in zip(tabs, file_names):
        with tab:
            df = load_csv(file_name)
            if df.empty:
                st.caption(f"{file_name} 파일이 아직 없습니다.")
            else:
                st.dataframe(df.head(20), width="stretch")


def render_next_steps() -> None:
    render_section_title("6. 면접 시연 흐름", "2~3분 안에 직무 적합성을 설명하기 위한 추천 순서입니다.")
    demo_flow = pd.DataFrame(
        [
            {"순서": 1, "화면": "Home", "설명 포인트": "프로젝트 목적, Mock data policy, 전체 업무 흐름"},
            {"순서": 2, "화면": "Dashboard", "설명 포인트": "저장매체, 반출, DLP/DRM 현황을 한 화면에서 요약"},
            {"순서": 3, "화면": "Export Approval", "설명 포인트": "승인번호, 수신처, 사후점검 기반 반출 통제"},
            {"순서": 4, "화면": "DLP/DRM Log Review", "설명 포인트": "개인메일, USB, DRM 해제, 승인번호 누락 점검"},
            {"순서": 5, "화면": "Control Evidence Matrix", "설명 포인트": "점검항목과 증빙 데이터, 조치 필요사항 연결"},
            {"순서": 6, "화면": "Monthly Report", "설명 포인트": "월별 점검 결과를 보고서로 정리하고 다운로드"},
        ]
    )
    st.dataframe(demo_flow, width="stretch", hide_index=True)


def render_quality_gate_summary() -> None:
    render_section_title("7. 품질 게이트 증빙", "포트폴리오가 실행과 검증까지 고려되어 있음을 보여주는 산출물입니다.")

    root = DATA_DIR.parent
    quality_files = [
        ("검증 스크립트", "scripts/check_all.py"),
        ("보안 스캔", "scripts/security_scan.py"),
        ("라이선스 보고서", "docs/dependency_licenses.md"),
        ("SBOM", "sbom/cyclonedx.json"),
        ("월별 보고서 샘플", "reports/monthly_security_report_sample.md"),
    ]
    rows = [
        {
            "항목": label,
            "파일": path_text,
            "상태": "확인됨" if (root / path_text).exists() else "확인 필요",
        }
        for label, path_text in quality_files
    ]

    st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)
    render_page_footer_note(
        "이 홈 화면은 실제 운영 시스템이 아니라, 면접관에게 프로젝트 범위와 검증 상태를 빠르게 설명하기 위한 시작 화면입니다."
    )


def main() -> None:
    configure_page()
    inject_global_css()
    render_sidebar()
    render_header()
    render_project_summary()
    render_feature_cards()
    render_file_status()
    render_dashboard_preview()
    render_sample_tables()
    render_next_steps()
    render_quality_gate_summary()


if __name__ == "__main__":
    main()
