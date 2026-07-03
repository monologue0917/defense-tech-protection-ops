from __future__ import annotations

from datetime import date, timedelta

from dtpoc.domain.rules import (
    classify_dlp_event,
    classify_drm_event,
    classify_export_request,
    classify_laptop_export_check,
    classify_media_status,
    has_personal_mail,
)


def test_external_transfer_without_approval_id() -> None:
    result = classify_dlp_event(
        {
            "action": "NETWORK_TRANSFER",
            "channel": "NETWORK_TRANSFER",
            "approval_id": "",
            "recipient": "partner@example.com",
            "file_classification": "INTERNAL",
        }
    )
    assert result == "EXTERNAL_TRANSFER_WITHOUT_APPROVAL"


def test_personal_email_recipient() -> None:
    assert has_personal_mail("someone@gmail.com")
    result = classify_export_request(
        {
            "approval_status": "APPROVED",
            "approval_id": "APR-1",
            "file_classification": "INTERNAL",
            "approver_name": "Approver",
            "export_channel": "EXTERNAL_EMAIL",
            "recipient": "person@naver.com",
            "post_review_status": "COMPLETED",
            "export_purpose": "Mock collaboration",
        }
    )
    assert result == "PERSONAL_EMAIL_RECIPIENT"


def test_usb_write_event() -> None:
    result = classify_dlp_event(
        {
            "action": "USB_WRITE",
            "channel": "SECURE_USB",
            "approval_id": "APR-1",
            "recipient": "",
            "file_classification": "INTERNAL",
        }
    )
    assert result == "USB_WRITE_EVENT"


def test_drm_decrypt_without_approval_id() -> None:
    result = classify_drm_event(
        {
            "action": "DRM_DECRYPT",
            "approval_id": "",
            "file_classification": "CONFIDENTIAL",
            "approval_status": "",
        }
    )
    assert result == "DRM_DECRYPT_WITHOUT_APPROVAL"


def test_overdue_or_issued_media_classification() -> None:
    overdue = classify_media_status(
        {
            "media_status": "ISSUED",
            "due_date": date.today() - timedelta(days=1),
        }
    )
    issued = classify_media_status(
        {
            "media_status": "ISSUED",
            "due_date": date.today() + timedelta(days=7),
        }
    )
    assert overdue == "ACTION_REQUIRED_OVERDUE"
    assert issued == "ISSUED_ACTIVE"


def test_post_review_pending_export() -> None:
    result = classify_export_request(
        {
            "approval_status": "EXPORTED",
            "approval_id": "APR-2",
            "file_classification": "INTERNAL",
            "approver_name": "Approver",
            "export_channel": "SECURE_GATEWAY",
            "recipient": "partner@example.com",
            "post_review_status": "PENDING",
            "export_purpose": "Mock transfer",
        }
    )
    assert result == "POST_REVIEW_PENDING"


def test_laptop_post_check_pending() -> None:
    result = classify_laptop_export_check(
        {
            "check_result": "EXPORT_ALLOWED",
            "post_check_status": "PENDING",
            "edr_status": "NORMAL",
            "contains_sensitive_data": False,
            "drm_decryption_requested": False,
            "external_storage_history": False,
            "approver_name": "Approver",
        }
    )
    assert result == "POST_CHECK_PENDING"
