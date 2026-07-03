from __future__ import annotations

from dtpoc.data.loader import load_control_evidence_matrix
from dtpoc.domain.metrics import count_controls_by_risk, count_controls_by_status
from dtpoc.domain.rules import classify_control_status

REQUIRED_CONTROL_AREAS = {
    "저장매체 관리",
    "자료반출 승인",
    "노트북/보안매체 반출 점검",
    "DLP 로그 점검",
    "DRM 로그 점검",
    "망연계/외부메일 반출 통제",
    "문서중앙화/문서통제",
    "월별 보고/증빙관리",
    "Mock Data Policy",
    "품질 게이트/보안 스캔",
    "오픈소스 라이선스/SBOM",
    "신원조사/출입통제 이해",
}


def test_all_required_control_areas_exist() -> None:
    df = load_control_evidence_matrix()

    assert REQUIRED_CONTROL_AREAS.issubset(set(df["control_area"]))


def test_destiny_ecm_row_is_concept_only() -> None:
    df = load_control_evidence_matrix()
    destiny_rows = df[df["real_world_reference"].str.contains("Destiny ECM", case=False, na=False)]

    assert len(destiny_rows) == 1
    row = destiny_rows.iloc[0]
    assert row["control_area"] == "문서중앙화/문서통제"
    assert row["current_status"] == "CONCEPT_COVERED"
    assert "No real Destiny ECM installation or replication" in row["implementation_scope"]


def test_control_status_classifier_and_metrics() -> None:
    df = load_control_evidence_matrix()
    status_counts = count_controls_by_status(df)
    risk_counts = count_controls_by_risk(df)

    assert classify_control_status({"current_status": "COVERED"}) == "COVERED"
    assert classify_control_status({"current_status": "UNKNOWN"}) == "REVIEW_REQUIRED"
    assert status_counts["COVERED"] >= 1
    assert risk_counts["HIGH"] >= 1
