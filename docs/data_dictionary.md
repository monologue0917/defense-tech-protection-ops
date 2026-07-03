# 데이터 사전

> 프로젝트: Defense-Tech Protection Ops Center  
> 문서 목적: 저장매체 관리, 자료반출 승인, DLP/DRM Mock 로그 점검, 월별 보고서 생성을 위한 데이터 구조 정의  
> 데이터 기준: 전부 가상 Mock 데이터  
> 보안 원칙: 실제 회사 데이터, 실제 방산자료, 실제 사용자 정보, 실제 장비 식별정보 사용 금지

---

## 1. 데이터 설계 원칙

본 프로젝트의 데이터는 방산기술보호 직무의 업무 흐름을 이해하고 시연하기 위한 가상 데이터다.

| 원칙 | 설명 |
|---|---|
| Mock 데이터 사용 | 실제 회사, 실제 임직원, 실제 장비, 실제 방산자료를 사용하지 않는다. |
| 증빙 가능성 중심 | 승인번호, 점검상태, 조치상태, 로그ID를 통해 이력 추적이 가능하게 설계한다. |
| 업무 연결성 중심 | 저장매체, 자료반출, DLP/DRM 로그, 월별 보고서가 서로 연결되도록 한다. |
| 최소 개인정보 | 실제 개인정보를 사용하지 않고 가상 이름과 가상 부서를 사용한다. |
| 감사 대응 형태 | 월별 점검, 이상 이벤트, 조치현황을 보고서로 만들 수 있게 설계한다. |

---

## 2. 전체 데이터 파일 구성

| 파일명 | 설명 | 주요 사용 화면 |
|---|---|---|
| `mock_media_inventory.csv` | 저장매체 발급·회수 관리대장 | 저장매체 관리, 대시보드, 월별 보고서 |
| `mock_laptop_export.csv` | 노트북/보안매체 반출 점검대장 | 노트북 반출 점검, 월별 보고서 |
| `mock_export_requests.csv` | 자료반출 신청·승인 대장 | 자료반출 승인, 대시보드, 월별 보고서 |
| `mock_dlp_logs.csv` | DLP Mock 로그 | DLP 로그 점검, 이상징후 탐지 |
| `mock_drm_logs.csv` | DRM Mock 로그 | DRM 로그 점검, 이상징후 탐지 |
| `mock_users.csv` | 가상 사용자/부서 기준정보 | 필터, 사용자별 집계 |
| `mock_departments.csv` | 가상 부서 기준정보 | 부서별 집계 |
| `monthly_report_summary.csv` | 월별 보고서 집계 결과 | 월별 보고서 생성 |

---

## 3. 공통 코드 체계

### 3.1 상태값

| 필드 | 값 | 의미 |
|---|---|---|
| `status` | `NORMAL` | 정상 |
| `status` | `REVIEW_REQUIRED` | 확인 필요 |
| `status` | `RISK` | 위험 |
| `status` | `ACTION_IN_PROGRESS` | 조치 중 |
| `status` | `ACTION_COMPLETED` | 조치 완료 |

### 3.2 승인상태

| 필드 | 값 | 의미 |
|---|---|---|
| `approval_status` | `REQUESTED` | 신청 |
| `approval_status` | `UNDER_REVIEW` | 검토 중 |
| `approval_status` | `APPROVED` | 승인 |
| `approval_status` | `REJECTED` | 반려 |
| `approval_status` | `EXPORTED` | 반출 완료 |
| `approval_status` | `POST_REVIEW_COMPLETED` | 사후점검 완료 |

### 3.3 위험도

| 필드 | 값 | 의미 |
|---|---|---|
| `risk_level` | `LOW` | 낮음 |
| `risk_level` | `MEDIUM` | 중간 |
| `risk_level` | `HIGH` | 높음 |
| `risk_level` | `CRITICAL` | 심각 |

### 3.4 보안등급

| 필드 | 값 | 의미 |
|---|---|---|
| `file_classification` | `PUBLIC` | 일반 |
| `file_classification` | `INTERNAL` | 사내한 |
| `file_classification` | `CONFIDENTIAL` | 대외비 |
| `file_classification` | `RESTRICTED` | 제한자료 |

---

## 4. 저장매체 관리대장

파일명: `mock_media_inventory.csv`

### 4.1 목적

USB, 보안 USB, 외장하드, 기타 저장매체의 발급·회수·미회수·분실·폐기 상태를 관리하기 위한 데이터다.

### 4.2 컬럼 정의

| 컬럼명 | 타입 | 필수 | 예시 | 설명 |
|---|---|---:|---|---|
| `media_id` | string | Y | `MED-2026-001` | 저장매체 관리번호 |
| `media_type` | string | Y | `SECURE_USB` | 매체 종류 |
| `serial_number` | string | Y | `SN-MOCK-0001` | 가상 시리얼번호 |
| `assigned_user_id` | string | N | `USR-001` | 사용자 ID |
| `assigned_user_name` | string | N | `홍길동` | 가상 사용자명 |
| `department_id` | string | N | `DEP-001` | 부서 ID |
| `department_name` | string | N | `연구지원팀` | 가상 부서명 |
| `issued_date` | date | N | `2026-07-01` | 발급일 |
| `due_date` | date | N | `2026-07-15` | 회수예정일 |
| `returned_date` | date | N | `2026-07-14` | 회수일 |
| `purpose` | string | N | `협업자료 전달` | 사용 목적 |
| `approver_id` | string | N | `USR-900` | 승인자 ID |
| `approver_name` | string | N | `김승인` | 가상 승인자명 |
| `media_status` | string | Y | `ISSUED` | 매체 상태 |
| `notes` | string | N | `Mock data` | 비고 |

### 4.3 매체 종류

| 값 | 의미 |
|---|---|
| `USB` | 일반 USB |
| `SECURE_USB` | 보안 USB |
| `EXTERNAL_HDD` | 외장하드 |
| `LAPTOP_STORAGE` | 노트북 내장 저장장치 |
| `OTHER` | 기타 저장매체 |

### 4.4 매체 상태

| 값 | 의미 |
|---|---|
| `IN_STORAGE` | 보관 중 |
| `ISSUED` | 발급 중 |
| `RETURNED` | 회수 완료 |
| `OVERDUE` | 회수예정일 초과 |
| `LOST_REPORTED` | 분실 신고 |
| `DISPOSED` | 폐기 완료 |

### 4.5 주요 검증 규칙

| 규칙 ID | 조건 | 결과 |
|---|---|---|
| `MEDIA-R001` | `media_status = ISSUED` AND `due_date < today` | 회수예정일 초과 |
| `MEDIA-R002` | `media_status = ISSUED` AND `assigned_user_id` 비어 있음 | 데이터 오류 |
| `MEDIA-R003` | `media_status = RETURNED` AND `returned_date` 비어 있음 | 데이터 오류 |
| `MEDIA-R004` | `media_status = LOST_REPORTED` | 즉시 확인 필요 |

---

## 5. 노트북/보안매체 반출 점검대장

파일명: `mock_laptop_export.csv`

### 5.1 목적

노트북 또는 보안매체 반출 시 승인, 보안자료 포함 여부, DRM 해제 여부, 복귀 후 점검 상태를 관리하기 위한 데이터다.

### 5.2 컬럼 정의

| 컬럼명 | 타입 | 필수 | 예시 | 설명 |
|---|---|---:|---|---|
| `check_id` | string | Y | `CHK-2026-001` | 점검번호 |
| `requester_id` | string | Y | `USR-001` | 반출자 ID |
| `requester_name` | string | Y | `홍길동` | 가상 반출자명 |
| `department_id` | string | Y | `DEP-001` | 부서 ID |
| `department_name` | string | Y | `연구지원팀` | 부서명 |
| `device_id` | string | Y | `LAP-2026-001` | 장비번호 |
| `device_type` | string | Y | `LAPTOP` | 장비 종류 |
| `export_purpose` | string | Y | `외부 회의 자료 확인` | 반출 목적 |
| `export_date` | date | Y | `2026-07-03` | 반출일 |
| `expected_return_date` | date | Y | `2026-07-05` | 복귀예정일 |
| `actual_return_date` | date | N | `2026-07-05` | 실제 복귀일 |
| `contains_sensitive_data` | boolean | Y | `false` | 보안자료 포함 여부 |
| `drm_decryption_requested` | boolean | Y | `false` | DRM 해제 요청 여부 |
| `external_storage_history` | boolean | Y | `true` | 저장매체 연결 이력 여부 |
| `edr_status` | string | Y | `NORMAL` | 백신/EDR 상태 |
| `approver_name` | string | N | `김승인` | 승인자 |
| `check_result` | string | Y | `EXPORT_ALLOWED` | 점검결과 |
| `post_check_status` | string | Y | `COMPLETED` | 복귀 후 점검 상태 |
| `notes` | string | N | `Mock data` | 비고 |

### 5.3 점검결과 값

| 값 | 의미 |
|---|---|
| `EXPORT_ALLOWED` | 반출 가능 |
| `ADDITIONAL_REVIEW` | 추가 검토 |
| `EXPORT_DENIED` | 반출 불가 |
| `POST_CHECK_REQUIRED` | 복귀 후 점검 필요 |

### 5.4 주요 검증 규칙

| 규칙 ID | 조건 | 결과 |
|---|---|---|
| `LAPTOP-R001` | `contains_sensitive_data = true` AND `approver_name` 비어 있음 | 추가 검토 |
| `LAPTOP-R002` | `drm_decryption_requested = true` AND 승인번호 없음 | 확인 필요 |
| `LAPTOP-R003` | `actual_return_date` 비어 있음 AND `expected_return_date < today` | 복귀점검 필요 |
| `LAPTOP-R004` | `edr_status != NORMAL` | 반출 제한 검토 |

---

## 6. 자료반출 신청·승인 대장

파일명: `mock_export_requests.csv`

### 6.1 목적

자료반출 신청, 승인, 반려, 반출완료, 사후점검 상태를 관리하기 위한 데이터다.

### 6.2 컬럼 정의

| 컬럼명 | 타입 | 필수 | 예시 | 설명 |
|---|---|---:|---|---|
| `export_id` | string | Y | `EXP-2026-001` | 반출 신청번호 |
| `requester_id` | string | Y | `USR-001` | 신청자 ID |
| `requester_name` | string | Y | `홍길동` | 가상 신청자명 |
| `department_id` | string | Y | `DEP-001` | 부서 ID |
| `department_name` | string | Y | `연구지원팀` | 부서명 |
| `export_channel` | string | Y | `SECURE_GATEWAY` | 반출수단 |
| `recipient` | string | N | `partner@example.com` | 수신자 |
| `file_name` | string | Y | `test_result_mock.xlsx` | 가상 파일명 |
| `file_classification` | string | Y | `CONFIDENTIAL` | 보안등급 |
| `export_purpose` | string | Y | `협업 검토용` | 반출목적 |
| `requested_at` | datetime | Y | `2026-07-01 09:20` | 신청일시 |
| `approver_id` | string | N | `USR-900` | 승인자 ID |
| `approver_name` | string | N | `김승인` | 승인자명 |
| `approval_status` | string | Y | `APPROVED` | 승인상태 |
| `approval_id` | string | N | `APR-2026-001` | 승인번호 |
| `exported_at` | datetime | N | `2026-07-01 14:10` | 반출일시 |
| `post_review_status` | string | Y | `COMPLETED` | 사후점검 상태 |
| `notes` | string | N | `Mock data` | 비고 |

### 6.3 반출수단

| 값 | 의미 |
|---|---|
| `SECURE_GATEWAY` | 망연계/자료교환 시스템 |
| `EXTERNAL_EMAIL` | 외부메일 |
| `SECURE_USB` | 보안 USB |
| `EXTERNAL_HDD` | 외장하드 |
| `LAPTOP_EXPORT` | 노트북 반출 |
| `OTHER` | 기타 |

### 6.4 주요 검증 규칙

| 규칙 ID | 조건 | 결과 |
|---|---|---|
| `EXPORT-R001` | `approval_status = APPROVED` AND `approval_id` 비어 있음 | 데이터 오류 |
| `EXPORT-R002` | `file_classification IN (CONFIDENTIAL, RESTRICTED)` AND `approver_name` 비어 있음 | 확인 필요 |
| `EXPORT-R003` | `export_channel = EXTERNAL_EMAIL` AND 개인메일 도메인 | 위험 |
| `EXPORT-R004` | `approval_status = EXPORTED` AND `post_review_status != COMPLETED` | 사후점검 필요 |
| `EXPORT-R005` | `export_purpose` 비어 있음 | 반려 검토 |

---

## 7. DLP Mock 로그

파일명: `mock_dlp_logs.csv`

### 7.1 목적

DLP 이벤트를 가상으로 생성하여 승인번호 없는 외부전송, USB 쓰기, 야간 대량 반출, 개인메일 전송 등을 점검하기 위한 데이터다.

### 7.2 컬럼 정의

| 컬럼명 | 타입 | 필수 | 예시 | 설명 |
|---|---|---:|---|---|
| `event_id` | string | Y | `DLP-2026-001` | DLP 이벤트 ID |
| `event_time` | datetime | Y | `2026-07-01 21:14` | 이벤트 발생시각 |
| `user_id` | string | Y | `USR-001` | 사용자 ID |
| `user_name` | string | Y | `홍길동` | 가상 사용자명 |
| `department_id` | string | Y | `DEP-001` | 부서 ID |
| `department_name` | string | Y | `연구지원팀` | 부서명 |
| `action` | string | Y | `EMAIL_ATTACHMENT` | 행위 |
| `file_name` | string | Y | `test_result_mock.xlsx` | 가상 파일명 |
| `file_classification` | string | Y | `CONFIDENTIAL` | 보안등급 |
| `channel` | string | Y | `EXTERNAL_EMAIL` | 전송수단 |
| `recipient` | string | N | `user@gmail.com` | 수신자 |
| `approval_id` | string | N | `APR-2026-001` | 승인번호 |
| `dlp_detected` | boolean | Y | `true` | DLP 탐지 여부 |
| `risk_level` | string | Y | `HIGH` | 위험도 |
| `status` | string | Y | `REVIEW_REQUIRED` | 조치상태 |
| `rule_id` | string | N | `DLP-R001` | 탐지 규칙 ID |

### 7.3 행위 값

| 값 | 의미 |
|---|---|
| `FILE_EXPORT` | 파일 반출 |
| `USB_WRITE` | USB 쓰기 |
| `EMAIL_ATTACHMENT` | 이메일 첨부 |
| `NETWORK_TRANSFER` | 네트워크 전송 |
| `PRINT` | 출력 |
| `BULK_EXPORT` | 대량 반출 |

### 7.4 주요 탐지 규칙

| 규칙 ID | 조건 | 결과 |
|---|---|---|
| `DLP-R001` | 외부전송 이벤트 AND `approval_id` 비어 있음 | 위험 |
| `DLP-R002` | 20:00~06:00 사이 대량 반출 | 확인 필요 |
| `DLP-R003` | `action = USB_WRITE` | 저장매체 승인번호 확인 |
| `DLP-R004` | 개인메일 도메인 포함 | 위험 |
| `DLP-R005` | `file_classification = RESTRICTED` AND 승인번호 없음 | 위험 |

---

## 8. DRM Mock 로그

파일명: `mock_drm_logs.csv`

### 8.1 목적

DRM 해제, 권한 변경, 출력 권한 부여 이벤트를 가상으로 생성하여 승인번호 누락 여부와 권한 변경 이력을 점검하기 위한 데이터다.

### 8.2 컬럼 정의

| 컬럼명 | 타입 | 필수 | 예시 | 설명 |
|---|---|---:|---|---|
| `event_id` | string | Y | `DRM-2026-001` | DRM 이벤트 ID |
| `event_time` | datetime | Y | `2026-07-01 10:30` | 이벤트 발생시각 |
| `user_id` | string | Y | `USR-001` | 사용자 ID |
| `user_name` | string | Y | `홍길동` | 가상 사용자명 |
| `department_id` | string | Y | `DEP-001` | 부서 ID |
| `department_name` | string | Y | `연구지원팀` | 부서명 |
| `action` | string | Y | `DRM_DECRYPT` | DRM 행위 |
| `file_name` | string | Y | `spec_mock.docx` | 가상 파일명 |
| `file_classification` | string | Y | `CONFIDENTIAL` | 보안등급 |
| `approval_id` | string | N | `APR-2026-001` | 승인번호 |
| `approval_status` | string | N | `APPROVED` | 승인상태 |
| `risk_level` | string | Y | `MEDIUM` | 위험도 |
| `status` | string | Y | `REVIEW_REQUIRED` | 조치상태 |
| `rule_id` | string | N | `DRM-R001` | 탐지 규칙 ID |

### 8.3 DRM 행위 값

| 값 | 의미 |
|---|---|
| `DRM_DECRYPT` | DRM 암호화 해제 |
| `PERMISSION_CHANGE` | 권한 변경 |
| `PRINT_PERMISSION_GRANTED` | 출력 권한 부여 |
| `VIEW_PERMISSION_GRANTED` | 열람 권한 부여 |

### 8.4 주요 탐지 규칙

| 규칙 ID | 조건 | 결과 |
|---|---|---|
| `DRM-R001` | `action = DRM_DECRYPT` AND `approval_id` 비어 있음 | 위험 |
| `DRM-R002` | `file_classification IN (CONFIDENTIAL, RESTRICTED)` AND 승인번호 없음 | 위험 |
| `DRM-R003` | 권한 변경 이벤트 반복 발생 | 확인 필요 |
| `DRM-R004` | 출력 권한 부여 후 반출 이벤트 발생 | 확인 필요 |

---

## 9. 사용자 기준정보

파일명: `mock_users.csv`

### 9.1 목적

가상 사용자와 부서 정보를 연결하기 위한 기준정보다.

### 9.2 컬럼 정의

| 컬럼명 | 타입 | 필수 | 예시 | 설명 |
|---|---|---:|---|---|
| `user_id` | string | Y | `USR-001` | 사용자 ID |
| `user_name` | string | Y | `홍길동` | 가상 사용자명 |
| `department_id` | string | Y | `DEP-001` | 부서 ID |
| `department_name` | string | Y | `연구지원팀` | 부서명 |
| `role` | string | Y | `REQUESTER` | 역할 |
| `is_active` | boolean | Y | `true` | 활성 여부 |

### 9.3 역할 값

| 값 | 의미 |
|---|---|
| `REQUESTER` | 신청자 |
| `APPROVER` | 승인자 |
| `SECURITY_OPERATOR` | 보안담당자 |
| `DEPARTMENT_MANAGER` | 부서장 |

---

## 10. 부서 기준정보

파일명: `mock_departments.csv`

### 10.1 목적

부서별 자료반출, 저장매체, DLP/DRM 이벤트 집계에 사용한다.

### 10.2 컬럼 정의

| 컬럼명 | 타입 | 필수 | 예시 | 설명 |
|---|---|---:|---|---|
| `department_id` | string | Y | `DEP-001` | 부서 ID |
| `department_name` | string | Y | `연구지원팀` | 가상 부서명 |
| `department_type` | string | Y | `SUPPORT` | 부서 유형 |
| `manager_user_id` | string | N | `USR-900` | 부서장 ID |

---

## 11. 월별 보고서 집계 데이터

파일명: `monthly_report_summary.csv`

### 11.1 목적

월별 보안점검 보고서 생성을 위한 집계 결과 데이터다.

### 11.2 컬럼 정의

| 컬럼명 | 타입 | 필수 | 예시 | 설명 |
|---|---|---:|---|---|
| `report_month` | string | Y | `2026-07` | 보고 월 |
| `total_export_requests` | integer | Y | `42` | 전체 자료반출 신청 |
| `approved_exports` | integer | Y | `36` | 승인 완료 |
| `rejected_exports` | integer | Y | `4` | 반려 |
| `pending_exports` | integer | Y | `2` | 검토 중 |
| `total_media_count` | integer | Y | `128` | 전체 저장매체 |
| `issued_media_count` | integer | Y | `27` | 발급 중 저장매체 |
| `overdue_media_count` | integer | Y | `2` | 회수예정일 초과 |
| `dlp_event_count` | integer | Y | `18` | DLP 이벤트 |
| `drm_event_count` | integer | Y | `11` | DRM 이벤트 |
| `review_required_count` | integer | Y | `9` | 확인 필요 |
| `risk_event_count` | integer | Y | `2` | 위험 이벤트 |
| `action_completed_count` | integer | Y | `20` | 조치 완료 |
| `action_pending_count` | integer | Y | `3` | 조치 대기 |

---

## 12. 테이블 관계

```text
mock_users.user_id
  ├─ mock_media_inventory.assigned_user_id
  ├─ mock_export_requests.requester_id
  ├─ mock_dlp_logs.user_id
  └─ mock_drm_logs.user_id

mock_departments.department_id
  ├─ mock_users.department_id
  ├─ mock_media_inventory.department_id
  ├─ mock_export_requests.department_id
  ├─ mock_dlp_logs.department_id
  └─ mock_drm_logs.department_id

mock_export_requests.approval_id
  ├─ mock_dlp_logs.approval_id
  └─ mock_drm_logs.approval_id
```

---

## 13. 대시보드 주요 지표 산출식

| 지표 | 산출식 |
|---|---|
| 미회수 저장매체 수 | `media_status IN ('ISSUED', 'OVERDUE')` |
| 회수예정일 초과 수 | `media_status = 'ISSUED' AND due_date < today` |
| 승인 대기 자료반출 수 | `approval_status IN ('REQUESTED', 'UNDER_REVIEW')` |
| 승인번호 누락 의심 수 | `approval_status = 'APPROVED' AND approval_id IS NULL` |
| DLP 확인필요 이벤트 | `mock_dlp_logs.status IN ('REVIEW_REQUIRED', 'RISK')` |
| DRM 승인 누락 의심 | `action = 'DRM_DECRYPT' AND approval_id IS NULL` |
| 사후점검 미완료 수 | `approval_status = 'EXPORTED' AND post_review_status != 'COMPLETED'` |

---

## 14. Mock 데이터 작성 시 금지사항

```text
실제 회사명 사용 금지
실제 LIG 내부 시스템명 사용 금지
실제 방산자료처럼 보이는 파일명 사용 금지
실제 임직원 이름 사용 금지
실제 장비 시리얼번호 사용 금지
실제 보안로그 사용 금지
실제 군사기술명 또는 무기체계 상세자료 사용 금지
DRM 우회·해제 기능처럼 보이는 데이터 사용 금지
DLP 우회 테스트처럼 보이는 데이터 사용 금지
```

---

## 15. 파일명 작성 기준

가상 파일명은 실제 방산자료처럼 보이지 않게 작성한다.

좋은 예시:

```text
test_result_mock.xlsx
inspection_log_mock.csv
partner_review_mock.docx
meeting_note_mock.pdf
sample_interface_document.pdf
```

피해야 할 예시:

```text
실제 무기체계명 포함 파일
실제 시험성적서처럼 보이는 파일
실제 도면번호처럼 보이는 파일
실제 군사작전 관련 파일
실제 협력사명 포함 파일
```

---

## 16. Control Evidence Matrix

파일명: `mock_control_evidence_matrix.csv`

### 16.1 목적

방산기술보호 통제영역을 Mock 증빙 데이터, 관련 화면, 현재 상태, 위험도, 조치 필요사항으로 연결하기 위한 감사/실태조사 대응형 매핑 데이터이다.

### 16.2 컬럼 정의

| 컬럼명 | 설명 |
|---|---|
| `control_id` | 가상 통제항목 ID |
| `control_area` | 저장매체 관리, 자료반출 승인, DLP/DRM 로그 점검 등 통제영역 |
| `control_item` | 점검 또는 통제 항목 |
| `control_objective` | 통제 목적 |
| `evidence_source` | 증빙 출처 설명 |
| `related_page` | 관련 Streamlit 화면 |
| `related_mock_data` | 관련 Mock CSV, 보고서, 스크립트, 문서 |
| `current_status` | `COVERED`, `REVIEW_REQUIRED`, `CONCEPT_COVERED`, `FUTURE_EXTENSION`, `NOT_APPLICABLE` |
| `risk_level` | `LOW`, `MEDIUM`, `HIGH`, `CRITICAL` |
| `action_needed` | 조치 필요사항 |
| `owner_role` | 가상 담당 역할 |
| `review_cycle` | 점검 주기 |
| `real_world_reference` | 공개자료 또는 실무 개념 참조 |
| `implementation_scope` | 구현 범위 및 제외 범위 |
| `notes` | Mock-only 참고사항 |

### 16.3 Destiny ECM 안전 범위

`문서중앙화/문서통제` 행에서 Destiny ECM은 공개 벤더 사례 기반의 문서중앙화 개념 참조로만 사용한다. 이 프로젝트는 Destiny ECM을 설치, 복제, 연동하지 않으며 내부 설정을 알고 있다고 주장하지 않는다.

---

## 17. 면접 설명용 요약

> 이 데이터 사전은 저장매체 관리, 자료반출 승인, DLP/DRM Mock 로그 점검, 월별 보고서 생성을 위해 필요한 가상 데이터 구조를 정의한 문서입니다. 실제 데이터는 사용하지 않았고, 승인번호와 로그를 연결해 보안담당자가 확인필요 이벤트를 추적할 수 있도록 설계했습니다.
