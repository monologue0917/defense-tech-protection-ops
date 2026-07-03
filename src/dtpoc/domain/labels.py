"""Display labels for domain codes."""

from __future__ import annotations

CONTROL_STATUS_LABELS = {
    "COVERED": "반영 완료",
    "REVIEW_REQUIRED": "확인 필요",
    "CONCEPT_COVERED": "개념 반영",
    "FUTURE_EXTENSION": "향후 확장",
    "NOT_APPLICABLE": "해당 없음",
}

CONTROL_AREA_LABELS = {
    "저장매체 관리": "저장매체 관리",
    "자료반출 승인": "자료반출 승인",
    "노트북/보안매체 반출 점검": "노트북/보안매체 반출 점검",
    "DLP 로그 점검": "DLP 로그 점검",
    "DRM 로그 점검": "DRM 로그 점검",
    "망연계/외부메일 반출 통제": "망연계/외부메일 반출 통제",
    "문서중앙화/문서통제": "문서중앙화/문서통제",
    "월별 보고/증빙관리": "월별 보고/증빙관리",
    "Mock Data Policy": "Mock Data Policy",
    "품질 게이트/보안 스캔": "품질 게이트/보안 스캔",
    "오픈소스 라이선스/SBOM": "오픈소스 라이선스/SBOM",
    "신원조사/출입통제 이해": "신원조사/출입통제 이해",
}

EVIDENCE_RISK_LABELS = {
    "LOW": "낮음",
    "MEDIUM": "중간",
    "HIGH": "높음",
    "CRITICAL": "심각",
}

MEDIA_STATUS_LABELS = {
    "IN_STORAGE": "보관 중",
    "ISSUED": "발급 중",
    "RETURNED": "회수 완료",
    "OVERDUE": "회수예정일 초과",
    "LOST_REPORTED": "분실 신고",
    "DISPOSED": "폐기 완료",
}

MEDIA_TYPE_LABELS = {
    "USB": "일반 USB",
    "SECURE_USB": "보안 USB",
    "EXTERNAL_HDD": "외장하드",
    "LAPTOP_STORAGE": "노트북 저장장치",
    "OTHER": "기타",
}

APPROVAL_STATUS_LABELS = {
    "REQUESTED": "신청",
    "UNDER_REVIEW": "검토 중",
    "APPROVED": "승인",
    "REJECTED": "반려",
    "EXPORTED": "반출 완료",
    "POST_REVIEW_COMPLETED": "사후점검 완료",
}

POST_REVIEW_LABELS = {
    "PENDING": "대기",
    "COMPLETED": "완료",
    "NOT_REQUIRED": "대상 아님",
}

RISK_LABELS = {
    "LOW": "낮음",
    "MEDIUM": "중간",
    "HIGH": "높음",
    "CRITICAL": "심각",
}

STATUS_LABELS = {
    "NORMAL": "정상",
    "REVIEW_REQUIRED": "확인 필요",
    "RISK": "위험",
    "ACTION_IN_PROGRESS": "조치 중",
    "ACTION_COMPLETED": "조치 완료",
}

CHANNEL_LABELS = {
    "SECURE_GATEWAY": "망연계 자료교환",
    "EXTERNAL_EMAIL": "외부메일",
    "SECURE_USB": "보안 USB",
    "EXTERNAL_HDD": "외장하드",
    "LAPTOP_EXPORT": "노트북 반출",
    "OTHER": "기타",
}

CLASSIFICATION_LABELS = {
    "PUBLIC": "일반",
    "INTERNAL": "사내",
    "CONFIDENTIAL": "대외비",
    "RESTRICTED": "제한자료",
}

DLP_ACTION_LABELS = {
    "FILE_EXPORT": "파일 반출",
    "USB_WRITE": "USB 쓰기",
    "EMAIL_ATTACHMENT": "이메일 첨부",
    "NETWORK_TRANSFER": "네트워크 전송",
    "PRINT": "출력",
    "BULK_EXPORT": "대량 반출",
}

DRM_ACTION_LABELS = {
    "DRM_DECRYPT": "DRM 해제",
    "PERMISSION_CHANGE": "권한 변경",
    "PRINT_PERMISSION_GRANTED": "출력 권한 부여",
    "VIEW_PERMISSION_GRANTED": "열람 권한 부여",
}

DEVICE_TYPE_LABELS = {
    "LAPTOP": "노트북",
    "SECURE_USB": "보안 USB",
    "USB": "일반 USB",
    "EXTERNAL_HDD": "외장하드",
    "OTHER": "기타",
}

CHECK_RESULT_LABELS = {
    "EXPORT_ALLOWED": "반출 가능",
    "ADDITIONAL_REVIEW": "추가 검토",
    "EXPORT_DENIED": "반출 불가",
    "POST_CHECK_REQUIRED": "복귀 점검 필요",
}

POST_CHECK_LABELS = {
    "COMPLETED": "완료",
    "PENDING": "대기",
    "NOT_REQUIRED": "대상 아님",
}

EDR_STATUS_LABELS = {
    "NORMAL": "정상",
    "WARNING": "경고",
    "ERROR": "오류",
    "NOT_APPLICABLE": "해당 없음",
}

MEDIA_REVIEW_LABELS = {
    "ACTION_REQUIRED_LOST": "즉시 조치",
    "ACTION_REQUIRED_OVERDUE": "회수예정일 초과",
    "ISSUED_ACTIVE": "발급 중 확인",
    "NORMAL": "정상",
    "REVIEW_REQUIRED": "확인 필요",
}

EXPORT_REVIEW_LABELS = {
    "MISSING_EXPORT_PURPOSE": "반출목적 누락",
    "MISSING_APPROVAL_ID": "승인번호 누락",
    "MISSING_APPROVER": "보안등급 자료 승인자 누락",
    "PERSONAL_EMAIL_RECIPIENT": "개인메일 수신자 확인",
    "POST_REVIEW_PENDING": "사후점검 필요",
    "UNDER_REVIEW": "검토 중",
    "REJECTED": "반려",
    "NORMAL": "정상",
}

DLP_REVIEW_LABELS = {
    "EXTERNAL_TRANSFER_WITHOUT_APPROVAL": "승인번호 없는 외부전송",
    "PERSONAL_EMAIL_RECIPIENT": "개인메일 수신자 포함",
    "USB_WRITE_EVENT": "USB 쓰기 이벤트",
    "BULK_EXPORT_EVENT": "대량 반출 이벤트",
    "CLASSIFIED_FILE_WITHOUT_APPROVAL": "보안등급 자료 승인 누락",
    "NORMAL": "정상",
}

DRM_REVIEW_LABELS = {
    "DRM_DECRYPT_WITHOUT_APPROVAL": "승인번호 없는 DRM 해제",
    "CLASSIFIED_DRM_DECRYPT_REVIEW": "보안등급 자료 DRM 해제 확인",
    "PERMISSION_CHANGE_EVENT": "권한 변경 이벤트",
    "PRINT_PERMISSION_GRANTED_EVENT": "출력 권한 부여 이벤트",
    "NORMAL": "정상",
}

LAPTOP_REVIEW_LABELS = {
    "EXPORT_DENIED": "반출 불가",
    "MISSING_APPROVER": "승인자 누락",
    "EDR_REVIEW_REQUIRED": "EDR 상태 확인",
    "SENSITIVE_DATA_DRM_REVIEW": "보안자료/DRM 추가검토",
    "SENSITIVE_DATA_STORAGE_REVIEW": "보안자료 및 저장매체 이력 확인",
    "ADDITIONAL_REVIEW": "추가 검토",
    "POST_CHECK_REQUIRED": "복귀 점검 필요",
    "POST_CHECK_PENDING": "사후점검 대기",
    "RETURN_OVERDUE": "복귀예정일 초과",
    "NORMAL": "정상",
}
