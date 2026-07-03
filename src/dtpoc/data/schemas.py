"""Expected Mock CSV schemas."""

from __future__ import annotations

MEDIA_INVENTORY_COLUMNS = [
    "media_id",
    "media_type",
    "serial_number",
    "assigned_user_id",
    "assigned_user_name",
    "department_id",
    "department_name",
    "issued_date",
    "due_date",
    "returned_date",
    "purpose",
    "approver_id",
    "approver_name",
    "media_status",
    "notes",
]

EXPORT_REQUEST_COLUMNS = [
    "export_id",
    "requester_id",
    "requester_name",
    "department_id",
    "department_name",
    "export_channel",
    "recipient",
    "file_name",
    "file_classification",
    "export_purpose",
    "requested_at",
    "approver_id",
    "approver_name",
    "approval_status",
    "approval_id",
    "exported_at",
    "post_review_status",
    "notes",
]

DLP_LOG_COLUMNS = [
    "event_id",
    "event_time",
    "user_id",
    "user_name",
    "department_id",
    "department_name",
    "action",
    "file_name",
    "file_classification",
    "channel",
    "recipient",
    "approval_id",
    "dlp_detected",
    "risk_level",
    "status",
    "rule_id",
]

DRM_LOG_COLUMNS = [
    "event_id",
    "event_time",
    "user_id",
    "user_name",
    "department_id",
    "department_name",
    "action",
    "file_name",
    "file_classification",
    "approval_id",
    "approval_status",
    "risk_level",
    "status",
    "rule_id",
]

LAPTOP_EXPORT_COLUMNS = [
    "check_id",
    "requester_id",
    "requester_name",
    "department_id",
    "department_name",
    "device_id",
    "device_type",
    "export_purpose",
    "export_date",
    "expected_return_date",
    "actual_return_date",
    "contains_sensitive_data",
    "drm_decryption_requested",
    "external_storage_history",
    "edr_status",
    "approver_id",
    "approver_name",
    "check_result",
    "post_check_status",
    "risk_level",
    "notes",
]

CONTROL_EVIDENCE_MATRIX_COLUMNS = [
    "control_id",
    "control_area",
    "control_item",
    "control_objective",
    "evidence_source",
    "related_page",
    "related_mock_data",
    "current_status",
    "risk_level",
    "action_needed",
    "owner_role",
    "review_cycle",
    "real_world_reference",
    "implementation_scope",
    "notes",
]

CONTROL_EVIDENCE_STATUS_VALUES = [
    "COVERED",
    "REVIEW_REQUIRED",
    "CONCEPT_COVERED",
    "FUTURE_EXTENSION",
    "NOT_APPLICABLE",
]

CONTROL_EVIDENCE_RISK_VALUES = [
    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL",
]

MOCK_FILE_SCHEMAS = {
    "mock_media_inventory.csv": MEDIA_INVENTORY_COLUMNS,
    "mock_export_requests.csv": EXPORT_REQUEST_COLUMNS,
    "mock_dlp_logs.csv": DLP_LOG_COLUMNS,
    "mock_drm_logs.csv": DRM_LOG_COLUMNS,
    "mock_laptop_export.csv": LAPTOP_EXPORT_COLUMNS,
    "mock_control_evidence_matrix.csv": CONTROL_EVIDENCE_MATRIX_COLUMNS,
}

MOCK_FILE_VALUE_RULES = {
    "mock_control_evidence_matrix.csv": {
        "current_status": CONTROL_EVIDENCE_STATUS_VALUES,
        "risk_level": CONTROL_EVIDENCE_RISK_VALUES,
    },
}
