from __future__ import annotations

from dtpoc.domain.labels import (
    APPROVAL_STATUS_LABELS,
    CONTROL_STATUS_LABELS,
    DLP_REVIEW_LABELS,
    DRM_REVIEW_LABELS,
    EXPORT_REVIEW_LABELS,
    LAPTOP_REVIEW_LABELS,
    MEDIA_REVIEW_LABELS,
    MEDIA_STATUS_LABELS,
)


def test_core_status_labels_are_korean_display_values() -> None:
    assert MEDIA_STATUS_LABELS["ISSUED"] == "발급 중"
    assert APPROVAL_STATUS_LABELS["UNDER_REVIEW"] == "검토 중"


def test_rule_result_labels_cover_shared_classifiers() -> None:
    assert EXPORT_REVIEW_LABELS["MISSING_APPROVAL_ID"] == "승인번호 누락"
    assert DLP_REVIEW_LABELS["USB_WRITE_EVENT"] == "USB 쓰기 이벤트"
    assert DRM_REVIEW_LABELS["DRM_DECRYPT_WITHOUT_APPROVAL"] == "승인번호 없는 DRM 해제"
    assert MEDIA_REVIEW_LABELS["ACTION_REQUIRED_OVERDUE"] == "회수예정일 초과"
    assert LAPTOP_REVIEW_LABELS["POST_CHECK_PENDING"] == "사후점검 대기"


def test_control_status_labels_cover_evidence_matrix_statuses() -> None:
    assert CONTROL_STATUS_LABELS["COVERED"] == "반영 완료"
    assert CONTROL_STATUS_LABELS["CONCEPT_COVERED"] == "개념 반영"
    assert CONTROL_STATUS_LABELS["FUTURE_EXTENSION"] == "향후 확장"
