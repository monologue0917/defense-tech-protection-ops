"""
5_monthly_report.py

Defense-Tech Protection Ops Center
월별 보안점검 보고서 페이지

목적:
- 저장매체, 자료반출, DLP/DRM Mock 로그를 월별로 집계한다.
- 미회수 저장매체, 승인번호 누락, 사후점검 미완료, DLP/DRM 확인필요 이벤트를 보고서 형태로 정리한다.
- Markdown 보고서를 생성하고 다운로드할 수 있게 한다.

주의:
- 실제 회사 데이터, 실제 방산자료, 실제 보안로그를 사용하지 않는다.
- 모든 데이터는 data/ 폴더의 Mock CSV를 기준으로 한다.
"""

from __future__ import annotations

from datetime import datetime

import pandas as pd
import streamlit as st

from dtpoc.config import APP_TITLE
from dtpoc.data.loader import (
    load_dlp_logs,
    load_drm_logs,
    load_export_requests,
    load_media_inventory,
)
from dtpoc.domain.labels import (
    DLP_REVIEW_LABELS,
    DRM_REVIEW_LABELS,
    EXPORT_REVIEW_LABELS,
    MEDIA_REVIEW_LABELS,
)
from dtpoc.domain.metrics import count_eq, safe_count
from dtpoc.domain.rules import (
    classify_dlp_event,
    classify_drm_event,
    classify_export_request,
    classify_media_status,
)
from dtpoc.ui.components import (
    filter_panel,
    render_info_panel,
    render_kpi_grid,
    render_mock_data_notice,
    render_page_footer_note,
    render_page_header,
    render_report_panel,
    render_section_title,
    render_sidebar_nav,
    render_table_caption,
)
from dtpoc.ui.styles import inject_global_css

PAGE_TITLE = "월별 보안점검 보고서"
count = safe_count


def configure_page() -> None:
    st.set_page_config(
        page_title=f"{APP_TITLE} - {PAGE_TITLE}",
        page_icon="📄",
        layout="wide",
    )


def classify_export(row: pd.Series) -> str:
    return EXPORT_REVIEW_LABELS.get(classify_export_request(row), "확인 필요")


def classify_dlp(row: pd.Series) -> str:
    return DLP_REVIEW_LABELS.get(classify_dlp_event(row), "확인 필요")


def classify_drm(row: pd.Series) -> str:
    return DRM_REVIEW_LABELS.get(classify_drm_event(row), "확인 필요")


def classify_media(row: pd.Series) -> str:
    return MEDIA_REVIEW_LABELS.get(classify_media_status(row), "확인 필요")


def add_review_columns(
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    media = media_df.copy()
    export = export_df.copy()
    dlp = dlp_df.copy()
    drm = drm_df.copy()

    if not media.empty:
        media["점검결과"] = media.apply(classify_media, axis=1)

    if not export.empty:
        export["점검결과"] = export.apply(classify_export, axis=1)

    if not dlp.empty:
        dlp["점검결과"] = dlp.apply(classify_dlp, axis=1)

    if not drm.empty:
        drm["점검결과"] = drm.apply(classify_drm, axis=1)

    return media, export, dlp, drm


def get_months(*dfs: pd.DataFrame) -> list[str]:
    months: set[str] = set()

    for df in dfs:
        if df.empty:
            continue

        for col in ["event_time", "requested_at", "issued_date", "exported_at"]:
            if col in df.columns:
                values = df[col].dropna()
                if not values.empty:
                    months.update(values.dt.strftime("%Y-%m").dropna().tolist())

    return sorted(months)


def filter_month(df: pd.DataFrame, month: str, date_columns: list[str]) -> pd.DataFrame:
    if df.empty or not month:
        return df

    masks = []
    for col in date_columns:
        if col in df.columns:
            masks.append(df[col].dt.strftime("%Y-%m") == month)

    if not masks:
        return df

    mask = masks[0]
    for next_mask in masks[1:]:
        mask = mask | next_mask

    return df[mask].copy()


def render_header() -> None:
    render_page_header(
        "월별 보안점검 보고서",
        "저장매체, 자료반출, DLP/DRM Mock 로그를 월별로 집계하고 Markdown 보고서로 정리합니다.",
        icon="REPORT",
        meta=["Monthly report", "Markdown export", "Audit-ready summary"],
    )
    render_mock_data_notice()


def render_month_selector(
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
) -> str:
    months = get_months(media_df, export_df, dlp_df, drm_df)

    if not months:
        st.info("월 정보를 찾을 수 없어 기본값 2026-07을 사용합니다.")
        return "2026-07"

    with filter_panel(
        "1. 보고 월 선택", "Mock 데이터에 포함된 날짜 기준으로 보고 월을 선택합니다."
    ):
        return st.selectbox("보고 월", options=months, index=len(months) - 1)


def render_metrics(
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
) -> dict[str, int]:
    render_section_title(
        "2. 월별 종합 요약",
        "보고 월 기준의 저장매체, 자료반출, DLP/DRM 확인 필요 항목을 집계합니다.",
    )

    export_review_required = (
        int((export_df["점검결과"] != "정상").sum())
        if not export_df.empty and "점검결과" in export_df.columns
        else 0
    )
    dlp_review_required = (
        int((dlp_df["점검결과"] != "정상").sum())
        if not dlp_df.empty and "점검결과" in dlp_df.columns
        else 0
    )
    drm_review_required = (
        int((drm_df["점검결과"] != "정상").sum())
        if not drm_df.empty and "점검결과" in drm_df.columns
        else 0
    )

    metrics = {
        "total_media": count(media_df),
        "issued_media": count_eq(media_df, "media_status", "ISSUED"),
        "overdue_media": count_eq(media_df, "media_status", "OVERDUE"),
        "lost_media": count_eq(media_df, "media_status", "LOST_REPORTED"),
        "total_exports": count(export_df),
        "approved_exports": count_eq(export_df, "approval_status", "APPROVED"),
        "rejected_exports": count_eq(export_df, "approval_status", "REJECTED"),
        "exported_exports": count_eq(export_df, "approval_status", "EXPORTED"),
        "post_pending": count_eq(export_df, "post_review_status", "PENDING"),
        "export_review_required": export_review_required,
        "total_dlp": count(dlp_df),
        "dlp_review_required": dlp_review_required,
        "total_drm": count(drm_df),
        "drm_review_required": drm_review_required,
        "action_completed": count_eq(dlp_df, "status", "ACTION_COMPLETED")
        + count_eq(drm_df, "status", "ACTION_COMPLETED"),
    }

    media_action = metrics["issued_media"] + metrics["overdue_media"]
    render_kpi_grid(
        [
            {
                "label": "저장매체 전체",
                "value": metrics["total_media"],
                "helper": "보고 월 기준",
                "tone": "neutral",
            },
            {
                "label": "미회수/초과",
                "value": media_action,
                "helper": "발급 중 + 회수예정일 초과",
                "tone": "danger" if metrics["overdue_media"] else "warning",
            },
            {
                "label": "자료반출 신청",
                "value": metrics["total_exports"],
                "helper": "Mock export requests",
                "tone": "neutral",
            },
            {
                "label": "사후점검 대기",
                "value": metrics["post_pending"],
                "helper": "반출 이후 추적 대상",
                "tone": "warning" if metrics["post_pending"] else "success",
            },
            {
                "label": "DLP 이벤트",
                "value": metrics["total_dlp"],
                "helper": "Mock DLP logs",
                "tone": "neutral",
            },
            {
                "label": "DLP 확인필요",
                "value": metrics["dlp_review_required"],
                "helper": "점검결과 정상 외",
                "tone": "danger" if metrics["dlp_review_required"] else "success",
            },
            {
                "label": "DRM 이벤트",
                "value": metrics["total_drm"],
                "helper": "Mock DRM logs",
                "tone": "neutral",
            },
            {
                "label": "DRM 확인필요",
                "value": metrics["drm_review_required"],
                "helper": "점검결과 정상 외",
                "tone": "danger" if metrics["drm_review_required"] else "success",
            },
        ]
    )
    render_info_panel(
        "보고 관점",
        "월별 보고서는 이벤트 나열이 아니라 확인 필요 항목, 조치 상태, 부서별 현황을 증빙 가능한 형태로 정리하는 것이 목적입니다.",
        tone="info",
    )

    return metrics


def render_report_sections(
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
) -> None:
    render_section_title(
        "3. 보고서 세부 표", "월별 보고서에 들어갈 확인 필요 항목을 업무 영역별로 분리합니다."
    )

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
        if media_df.empty:
            st.info("저장매체 데이터가 없습니다.")
        else:
            target = media_df[
                media_df["media_status"].fillna("").isin(["ISSUED", "OVERDUE", "LOST_REPORTED"])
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
                "점검결과",
                "notes",
            ]
            render_table_caption(
                "Media report items", "보고 월 기준 미회수, 초과, 분실신고 저장매체입니다."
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
            target = export_df[export_df["점검결과"] != "정상"].copy()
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
                "점검결과",
                "notes",
            ]
            render_table_caption("Export report items", "보고 월 기준 확인 필요 자료반출입니다.")
            st.dataframe(
                target[[c for c in columns if c in target.columns]],
                width="stretch",
                hide_index=True,
            )

    with tab3:
        st.markdown("### DLP 확인 필요")
        if dlp_df.empty:
            st.info("DLP 로그 데이터가 없습니다.")
        else:
            target = dlp_df[dlp_df["점검결과"] != "정상"].copy()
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
                "점검결과",
                "rule_id",
            ]
            render_table_caption(
                "DLP report items", "보고 월 기준 확인 필요 DLP Mock 이벤트입니다."
            )
            st.dataframe(
                target[[c for c in columns if c in target.columns]],
                width="stretch",
                hide_index=True,
            )

    with tab4:
        st.markdown("### DRM 확인 필요")
        if drm_df.empty:
            st.info("DRM 로그 데이터가 없습니다.")
        else:
            target = drm_df[drm_df["점검결과"] != "정상"].copy()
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
                "점검결과",
                "rule_id",
            ]
            render_table_caption(
                "DRM report items", "보고 월 기준 확인 필요 DRM Mock 이벤트입니다."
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
) -> pd.DataFrame:
    render_section_title("4. 부서별 현황", "자료반출, DLP, DRM 이벤트를 부서 기준으로 집계합니다.")

    rows: list[pd.DataFrame] = []

    if not export_df.empty and "department_name" in export_df.columns:
        rows.append(export_df.assign(source="자료반출")[["department_name", "source"]])

    if not dlp_df.empty and "department_name" in dlp_df.columns:
        rows.append(dlp_df.assign(source="DLP")[["department_name", "source"]])

    if not drm_df.empty and "department_name" in drm_df.columns:
        rows.append(drm_df.assign(source="DRM")[["department_name", "source"]])

    if not rows:
        st.info("부서별 집계 데이터가 없습니다.")
        return pd.DataFrame()

    combined = pd.concat(rows, ignore_index=True)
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
        "Department monthly summary", "자료반출, DLP, DRM 이벤트를 부서 기준으로 요약합니다."
    )
    st.dataframe(summary, width="stretch", hide_index=True)
    return summary


def make_markdown_table(df: pd.DataFrame, max_rows: int = 10) -> str:
    if df.empty:
        return "해당 없음"

    return df.head(max_rows).to_markdown(index=False)


def generate_markdown_report(
    report_month: str,
    metrics: dict[str, int],
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
    department_summary: pd.DataFrame,
) -> str:
    media_target = (
        media_df[
            media_df.get("media_status", pd.Series(dtype=str))
            .fillna("")
            .isin(["ISSUED", "OVERDUE", "LOST_REPORTED"])
        ]
        if not media_df.empty
        else pd.DataFrame()
    )

    export_target = (
        export_df[export_df["점검결과"] != "정상"]
        if not export_df.empty and "점검결과" in export_df.columns
        else pd.DataFrame()
    )
    dlp_target = (
        dlp_df[dlp_df["점검결과"] != "정상"]
        if not dlp_df.empty and "점검결과" in dlp_df.columns
        else pd.DataFrame()
    )
    drm_target = (
        drm_df[drm_df["점검결과"] != "정상"]
        if not drm_df.empty and "점검결과" in drm_df.columns
        else pd.DataFrame()
    )

    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return f"""# 월별 보안점검 보고서

> 프로젝트: Defense-Tech Protection Ops Center  
> 보고 월: {report_month}  
> 생성 시각: {generated_at}  
> 데이터 기준: 전부 가상 Mock 데이터  
> 주의: 실제 회사 내부정보, 실제 방산자료, 실제 보안로그를 사용하지 않음

---

## 1. 종합 요약

| 항목 | 건수 |
|---|---:|
| 저장매체 전체 | {metrics["total_media"]} |
| 발급 중 저장매체 | {metrics["issued_media"]} |
| 회수예정일 초과 저장매체 | {metrics["overdue_media"]} |
| 분실신고 저장매체 | {metrics["lost_media"]} |
| 자료반출 신청 | {metrics["total_exports"]} |
| 승인 완료 자료반출 | {metrics["approved_exports"]} |
| 반려 자료반출 | {metrics["rejected_exports"]} |
| 반출 완료 자료반출 | {metrics["exported_exports"]} |
| 사후점검 대기 | {metrics["post_pending"]} |
| 자료반출 확인 필요 | {metrics["export_review_required"]} |
| DLP 이벤트 | {metrics["total_dlp"]} |
| DLP 확인 필요 | {metrics["dlp_review_required"]} |
| DRM 이벤트 | {metrics["total_drm"]} |
| DRM 확인 필요 | {metrics["drm_review_required"]} |
| 로그 조치 완료 | {metrics["action_completed"]} |

---

## 2. 저장매체 확인 필요

{make_markdown_table(media_target[[c for c in ["media_id", "media_type", "assigned_user_name", "department_name", "due_date", "media_status", "점검결과", "notes"] if c in media_target.columns]])}

---

## 3. 자료반출 확인 필요

{make_markdown_table(export_target[[c for c in ["export_id", "requester_name", "department_name", "export_channel", "file_name", "file_classification", "approval_status", "approval_id", "post_review_status", "점검결과"] if c in export_target.columns]])}

---

## 4. DLP 확인 필요

{make_markdown_table(dlp_target[[c for c in ["event_id", "event_time", "user_name", "department_name", "action", "file_name", "channel", "approval_id", "risk_level", "status", "점검결과"] if c in dlp_target.columns]])}

---

## 5. DRM 확인 필요

{make_markdown_table(drm_target[[c for c in ["event_id", "event_time", "user_name", "department_name", "action", "file_name", "approval_id", "approval_status", "risk_level", "status", "점검결과"] if c in drm_target.columns]])}

---

## 6. 부서별 현황

{make_markdown_table(department_summary)}

---

## 7. 개선 필요사항

| 우선순위 | 개선 항목 | 내용 |
|---:|---|---|
| 1 | 승인번호 누락 점검 | 자료반출 승인대장과 DLP/DRM 로그의 승인번호 대조 |
| 2 | 저장매체 회수관리 | 회수예정일 초과 및 분실신고 매체 조치상태 관리 |
| 3 | 사후점검 관리 | 반출 완료 후 사후점검 미완료 건 추적 |
| 4 | 개인메일 수신자 점검 | 외부메일 반출 시 개인메일 도메인 여부 확인 |
| 5 | 월별 반복 이벤트 관리 | 반복 사용자/부서 대상 보안교육 또는 추가 확인 |

---

## 8. 면접 설명용 한 줄

> 본 보고서는 저장매체, 자료반출, DLP/DRM Mock 로그를 월별로 집계해 확인필요 이벤트와 조치대상을 증빙 가능한 형태로 정리한 샘플입니다.
"""


def render_report_download(
    report_month: str,
    metrics: dict[str, int],
    media_df: pd.DataFrame,
    export_df: pd.DataFrame,
    dlp_df: pd.DataFrame,
    drm_df: pd.DataFrame,
    department_summary: pd.DataFrame,
) -> None:
    render_section_title(
        "5. Markdown 보고서 생성", "면접 시연에서 바로 다운로드해 보여줄 수 있는 Mock 보고서입니다."
    )

    report = generate_markdown_report(
        report_month=report_month,
        metrics=metrics,
        media_df=media_df,
        export_df=export_df,
        dlp_df=dlp_df,
        drm_df=drm_df,
        department_summary=department_summary,
    )

    render_report_panel(
        "보고서 산출물",
        "아래 미리보기와 다운로드는 모두 Mock 데이터 기반입니다. 실제 회사 내부정보나 실제 보안로그를 포함하지 않습니다.",
    )

    with st.expander("보고서 미리보기", expanded=False):
        st.markdown(report)

    st.download_button(
        label="월별 보안점검 보고서 Markdown 다운로드",
        data=report,
        file_name=f"monthly_security_report_{report_month}.md",
        mime="text/markdown",
    )


def render_footer() -> None:
    render_page_footer_note(
        "면접 설명 포인트: 보안업무는 이벤트 확인에서 끝나는 것이 아니라 조치현황과 증빙자료를 남기는 것이 중요하다고 판단해 저장매체, 자료반출, DLP/DRM 로그 점검 결과를 월별 보고서로 요약하도록 설계했습니다."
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

    report_month = render_month_selector(media_df, export_df, dlp_df, drm_df)

    media_month = filter_month(media_df, report_month, ["issued_date", "due_date", "returned_date"])
    export_month = filter_month(export_df, report_month, ["requested_at", "exported_at"])
    dlp_month = filter_month(dlp_df, report_month, ["event_time"])
    drm_month = filter_month(drm_df, report_month, ["event_time"])

    media_month, export_month, dlp_month, drm_month = add_review_columns(
        media_month,
        export_month,
        dlp_month,
        drm_month,
    )

    metrics = render_metrics(media_month, export_month, dlp_month, drm_month)
    render_report_sections(media_month, export_month, dlp_month, drm_month)
    department_summary = render_department_summary(export_month, dlp_month, drm_month)
    render_report_download(
        report_month,
        metrics,
        media_month,
        export_month,
        dlp_month,
        drm_month,
        department_summary,
    )
    render_footer()


if __name__ == "__main__":
    main()
