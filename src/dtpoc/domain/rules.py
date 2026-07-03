"""Pure rule classifiers for Mock security operations data."""

from __future__ import annotations

from collections.abc import Mapping
from datetime import date
from typing import Any

import pandas as pd

PERSONAL_MAIL_DOMAINS = (
    "gmail.com",
    "naver.com",
    "daum.net",
    "outlook.com",
    "hotmail.com",
    "kakao.com",
)

CONTROL_STATUS_VALUES = {
    "COVERED",
    "REVIEW_REQUIRED",
    "CONCEPT_COVERED",
    "FUTURE_EXTENSION",
    "NOT_APPLICABLE",
}


def _get(row: Mapping[str, Any] | pd.Series, key: str, default: Any = "") -> Any:
    if hasattr(row, "get"):
        return row.get(key, default)
    return default


def is_blank(value: object) -> bool:
    return pd.isna(value) or str(value).strip() == ""


def has_personal_mail(value: object) -> bool:
    text = str(value or "").lower()
    return any(domain in text for domain in PERSONAL_MAIL_DOMAINS)


def _as_date(value: object) -> date | None:
    if isinstance(value, pd.Timestamp):
        return value.date()
    if isinstance(value, date):
        return value
    parsed = pd.to_datetime(value, errors="coerce")
    if pd.isna(parsed):
        return None
    return parsed.date()


def _as_bool(value: object) -> bool:
    if isinstance(value, bool):
        return value
    text = str(value or "").strip().lower()
    return text in {"true", "1", "yes", "y"}


def classify_media_status(row: Mapping[str, Any] | pd.Series) -> str:
    status = str(_get(row, "media_status", "")).strip()
    due_date = _as_date(_get(row, "due_date"))
    today = date.today()

    if status == "LOST_REPORTED":
        return "ACTION_REQUIRED_LOST"
    if status == "OVERDUE":
        return "ACTION_REQUIRED_OVERDUE"
    if status == "ISSUED" and due_date and due_date < today:
        return "ACTION_REQUIRED_OVERDUE"
    if status == "ISSUED":
        return "ISSUED_ACTIVE"
    if status in {"RETURNED", "IN_STORAGE", "DISPOSED"}:
        return "NORMAL"
    return "REVIEW_REQUIRED"


def classify_export_request(row: Mapping[str, Any] | pd.Series) -> str:
    approval_status = str(_get(row, "approval_status", "")).strip()
    approval_id = _get(row, "approval_id")
    file_classification = str(_get(row, "file_classification", "")).strip()
    approver_name = _get(row, "approver_name")
    export_channel = str(_get(row, "export_channel", "")).strip()
    recipient = _get(row, "recipient")
    post_review_status = str(_get(row, "post_review_status", "")).strip()
    export_purpose = _get(row, "export_purpose")

    if is_blank(export_purpose):
        return "MISSING_EXPORT_PURPOSE"
    if approval_status in {"APPROVED", "EXPORTED", "POST_REVIEW_COMPLETED"} and is_blank(
        approval_id
    ):
        return "MISSING_APPROVAL_ID"
    if file_classification in {"CONFIDENTIAL", "RESTRICTED"} and is_blank(approver_name):
        return "MISSING_APPROVER"
    if export_channel == "EXTERNAL_EMAIL" and has_personal_mail(recipient):
        return "PERSONAL_EMAIL_RECIPIENT"
    if approval_status == "EXPORTED" and post_review_status != "COMPLETED":
        return "POST_REVIEW_PENDING"
    if approval_status in {"REQUESTED", "UNDER_REVIEW"}:
        return "UNDER_REVIEW"
    if approval_status == "REJECTED":
        return "REJECTED"
    return "NORMAL"


def classify_dlp_event(row: Mapping[str, Any] | pd.Series) -> str:
    action = str(_get(row, "action", "")).strip()
    channel = str(_get(row, "channel", "")).strip()
    approval_id = _get(row, "approval_id")
    recipient = _get(row, "recipient")
    file_classification = str(_get(row, "file_classification", "")).strip()

    if channel in {
        "EXTERNAL_EMAIL",
        "NETWORK_TRANSFER",
        "SECURE_GATEWAY",
        "EXTERNAL_HDD",
    } and is_blank(approval_id):
        return "EXTERNAL_TRANSFER_WITHOUT_APPROVAL"
    if has_personal_mail(recipient):
        return "PERSONAL_EMAIL_RECIPIENT"
    if action == "USB_WRITE":
        return "USB_WRITE_EVENT"
    if action == "BULK_EXPORT":
        return "BULK_EXPORT_EVENT"
    if file_classification in {"CONFIDENTIAL", "RESTRICTED"} and is_blank(approval_id):
        return "CLASSIFIED_FILE_WITHOUT_APPROVAL"
    return "NORMAL"


def classify_drm_event(row: Mapping[str, Any] | pd.Series) -> str:
    action = str(_get(row, "action", "")).strip()
    approval_id = _get(row, "approval_id")
    file_classification = str(_get(row, "file_classification", "")).strip()
    approval_status = str(_get(row, "approval_status", "")).strip()

    if action == "DRM_DECRYPT" and is_blank(approval_id):
        return "DRM_DECRYPT_WITHOUT_APPROVAL"
    if (
        action == "DRM_DECRYPT"
        and file_classification in {"CONFIDENTIAL", "RESTRICTED"}
        and approval_status != "APPROVED"
    ):
        return "CLASSIFIED_DRM_DECRYPT_REVIEW"
    if action == "PERMISSION_CHANGE":
        return "PERMISSION_CHANGE_EVENT"
    if action == "PRINT_PERMISSION_GRANTED":
        return "PRINT_PERMISSION_GRANTED_EVENT"
    return "NORMAL"


def classify_laptop_export_check(row: Mapping[str, Any] | pd.Series) -> str:
    check_result = str(_get(row, "check_result", "")).strip()
    post_check_status = str(_get(row, "post_check_status", "")).strip()
    edr_status = str(_get(row, "edr_status", "")).strip()
    contains_sensitive_data = _as_bool(_get(row, "contains_sensitive_data", False))
    drm_decryption_requested = _as_bool(_get(row, "drm_decryption_requested", False))
    external_storage_history = _as_bool(_get(row, "external_storage_history", False))
    approver_name = _get(row, "approver_name")
    expected_return_date = _as_date(_get(row, "expected_return_date"))
    actual_return_date = _as_date(_get(row, "actual_return_date"))

    if check_result == "EXPORT_DENIED":
        return "EXPORT_DENIED"
    if is_blank(approver_name):
        return "MISSING_APPROVER"
    if edr_status in {"WARNING", "ERROR"}:
        return "EDR_REVIEW_REQUIRED"
    if contains_sensitive_data and drm_decryption_requested:
        return "SENSITIVE_DATA_DRM_REVIEW"
    if contains_sensitive_data and external_storage_history:
        return "SENSITIVE_DATA_STORAGE_REVIEW"
    if check_result == "ADDITIONAL_REVIEW":
        return "ADDITIONAL_REVIEW"
    if check_result == "POST_CHECK_REQUIRED":
        return "POST_CHECK_REQUIRED"
    if post_check_status == "PENDING":
        return "POST_CHECK_PENDING"
    if expected_return_date and not actual_return_date and expected_return_date < date.today():
        return "RETURN_OVERDUE"
    return "NORMAL"


def classify_control_status(row: Mapping[str, Any] | pd.Series) -> str:
    status = str(_get(row, "current_status", "")).strip()
    if status in CONTROL_STATUS_VALUES:
        return status
    return "REVIEW_REQUIRED"
