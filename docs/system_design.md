# System Design

## Defense-Tech Protection Ops Center

본 문서는 **Defense-Tech Protection Ops Center**의 시스템 설계 문서입니다.

이 프로젝트는 방산기술보호 직무의 핵심 업무인 **저장매체 관리, 노트북/보안매체 반출 점검, 자료반출 승인·통제, DLP/DRM Mock 로그 점검, 월별 보안점검 보고**를 가상 데이터 기반 로컬 실행형 웹앱으로 구현하는 것을 목표로 합니다.

본 시스템은 실제 회사 내부 시스템, 실제 방산자료, 실제 보안로그, 실제 DLP/DRM 제품과 연동하지 않습니다. 모든 데이터는 학습 및 면접 시연 목적의 **Mock 데이터**입니다.

---

## 1. 설계 목표

### 1.1 직무 적합성

시스템은 방산기술보호 직무의 공개 업무 키워드와 직접 연결되도록 설계합니다.

| 직무 업무 | 시스템 설계 반영 |
|---|---|
| 저장매체 현황관리 및 발급/회수 | 저장매체 관리 모듈 |
| 전산매체 반·출입 승인/통제 | 자료반출 신청·승인 모듈 |
| 노트북 및 보안매체 반출 점검 | 반출 점검 체크리스트 모듈 |
| 정보보호 관제 | DLP/DRM Mock 로그 점검 모듈 |
| 월별 자료반출 로그 점검 | 월별 보고서 생성 모듈 |
| 정보통신·시설·문서 보안 임무 | 망연계, 외부메일, DRM 복호화, 저장매체 통제 흐름 문서화 |

### 1.2 로컬 실행

보안 직무 포트폴리오의 성격상 외부 서버 배포보다 로컬 실행을 기본으로 합니다.

```text
실행 방식: 로컬 실행형 웹앱
화면 방식: 웹 대시보드
기본 주소: http://localhost:8501
데이터 저장: 로컬 CSV / SQLite / DuckDB
데이터 성격: Mock 데이터 전용
```

### 1.3 완성도 우선

이 프로젝트는 개발자 채용용 대규모 서비스가 아니라, 방산기술보호 직무 이해를 증명하기 위한 포트폴리오입니다.

따라서 설계 우선순위는 다음과 같습니다.

```text
1. 직무 연결성
2. 업무 흐름의 명확성
3. Mock 데이터 기반 시연 가능성
4. 보고서·증빙 형태의 결과물
5. 코드 구조의 단순성
```

---

## 2. 전체 아키텍처

```text
사용자
  │
  ▼
Streamlit UI
  │
  ├─ Dashboard Page
  ├─ Media Inventory Page
  ├─ Laptop Export Check Page
  ├─ Export Approval Page
  ├─ Log Review Page
  └─ Monthly Report Page
  │
  ▼
Service Layer
  │
  ├─ media_service.py
  ├─ laptop_check_service.py
  ├─ export_service.py
  ├─ log_analyzer.py
  ├─ policy_checker.py
  └─ report_generator.py
  │
  ▼
Data Layer
  │
  ├─ mock_media_inventory.csv
  ├─ mock_laptop_export.csv
  ├─ mock_export_requests.csv
  ├─ mock_dlp_logs.csv
  ├─ mock_drm_logs.csv
  └─ local SQLite/DuckDB database
```

---

## 3. 모듈 구성

## 3.1 Dashboard Module

### 목적

전체 보안운영 현황을 한 화면에서 확인합니다.

### 주요 지표

```text
전체 저장매체 수
발급중 저장매체 수
미회수 저장매체 수
회수예정일 초과 건수
자료반출 신청 건수
승인 대기 건수
승인 완료 건수
반려 건수
DLP 탐지 이벤트 수
DRM 해제 승인 누락 의심 건수
조치 대기 건수
조치 완료 건수
```

### 화면 구성

| 영역 | 내용 |
|---|---|
| KPI Cards | 주요 보안운영 지표 |
| Monthly Export Trend | 월별 자료반출 추이 |
| Department Export Summary | 부서별 자료반출 건수 |
| Risk Event Summary | 위험 이벤트 요약 |
| Action Required List | 조치 필요 건 목록 |

### 입력 데이터

```text
media_inventory
export_requests
dlp_logs
drm_logs
```

### 출력 결과

```text
월별 보안운영 현황 대시보드
위험 이벤트 요약
조치 필요 목록
```

---

## 3.2 Media Inventory Module

### 목적

USB, 보안 USB, 외장하드 등 저장매체의 발급·회수·미회수 상태를 관리합니다.

### 데이터 컬럼

| 컬럼 | 설명 | 예시 |
|---|---|---|
| media_id | 저장매체 관리번호 | MED-2026-001 |
| media_type | 저장매체 종류 | 보안USB |
| serial_number | 시리얼번호 | SN-9A72F1 |
| user_name | 사용자 | 홍길동 |
| department | 부서 | 개발1팀 |
| issued_at | 발급일 | 2026-07-01 |
| due_at | 회수예정일 | 2026-07-05 |
| returned_at | 회수일 | 2026-07-05 |
| purpose | 사용목적 | 협력업체 제출자료 이동 |
| approver | 승인자 | 팀장A |
| status | 상태 | 발급중 |
| note | 비고 | 반출 후 회수 예정 |

### 상태값

```text
보관중
발급중
회수완료
미회수
분실신고
폐기
```

### 주요 기능

```text
저장매체 신규 등록
발급 처리
회수 처리
미회수 매체 조회
회수예정일 초과 자동 표시
분실신고 상태 변경
CSV/Excel 다운로드
```

### 핵심 규칙

```text
회수예정일이 지났고 회수일이 비어 있으면 미회수로 표시
상태가 발급중인데 사용자 정보가 없으면 데이터 오류로 표시
분실신고 상태는 월별 보고서 조치 필요 항목에 포함
```

---

## 3.3 Laptop Export Check Module

### 목적

노트북 및 보안매체 반출 시 보안 점검 항목을 체크리스트로 기록합니다.

### 데이터 컬럼

| 컬럼 | 설명 | 예시 |
|---|---|---|
| check_id | 점검번호 | CHK-2026-001 |
| requester | 반출자 | 홍길동 |
| department | 부서 | 개발1팀 |
| device_id | 장비번호 | LAP-2026-032 |
| device_type | 장비종류 | 노트북 |
| export_purpose | 반출목적 | 출장 발표자료 확인 |
| export_date | 반출일 | 2026-07-02 |
| expected_return_date | 복귀예정일 | 2026-07-04 |
| contains_sensitive_data | 보안자료 포함 여부 | Y/N |
| drm_decrypted | DRM 해제 여부 | Y/N |
| removable_media_history | 저장매체 연결 이력 | Y/N |
| endpoint_status | 백신/EDR 상태 | 정상 |
| approver | 승인자 | 팀장A |
| check_result | 점검결과 | 반출가능 |
| note | 비고 | 복귀 후 재점검 |

### 체크리스트

```text
반출 승인서 확인
반출 목적 확인
반출 기간 확인
보안자료 포함 여부 확인
DRM 해제 여부 확인
저장매체 연결 이력 확인
백신/EDR 정상 여부 확인
복귀 후 점검 필요 여부 확인
```

### 점검결과

```text
반출가능
추가검토
반출불가
복귀점검필요
```

### 핵심 규칙

```text
보안자료 포함 + 승인자 없음 → 반출불가
DRM 해제 Y + 승인번호 없음 → 추가검토
백신/EDR 상태 비정상 → 반출불가
복귀예정일 초과 + 복귀점검 미완료 → 조치 필요
```

---

## 3.4 Export Approval Module

### 목적

자료반출 신청, 승인, 반려, 반출완료, 사후점검완료 흐름을 관리합니다.

### 데이터 컬럼

| 컬럼 | 설명 | 예시 |
|---|---|---|
| request_id | 신청번호 | EXP-2026-001 |
| requester | 신청자 | 홍길동 |
| department | 부서 | 개발1팀 |
| export_channel | 반출수단 | 망연계 |
| recipient | 수신자 | partner@example.com |
| file_name | 파일명 | test_result_summary.pdf |
| classification | 보안등급 | 대외비 |
| purpose | 반출목적 | 협력업체 검토 요청 |
| requested_at | 신청일 | 2026-07-01 |
| approval_status | 승인상태 | 승인 |
| approval_id | 승인번호 | APR-2026-001 |
| approver | 승인자 | 팀장A |
| exported_at | 반출일 | 2026-07-02 |
| post_review_status | 사후점검상태 | 완료 |
| note | 비고 | Mock 데이터 |

### 반출수단

```text
망연계
외부메일
보안USB
외장하드
노트북반출
기타
```

### 승인상태

```text
신청
검토중
승인
반려
반출완료
사후점검완료
```

### 핵심 규칙

```text
보안등급이 대외비 이상이고 승인자 없음 → 확인필요
외부메일 수신자가 개인메일 도메인 → 확인필요
DRM 해제 요청인데 승인번호 없음 → 위험
반출목적 미기재 → 반려대상
반출완료 후 사후점검 미완료 → 확인필요
```

---

## 3.5 Log Review Module

### 목적

DLP/DRM Mock 로그를 분석하여 승인 이력과 맞지 않는 이상징후를 탐지합니다.

### 데이터 컬럼

| 컬럼 | 설명 | 예시 |
|---|---|---|
| event_id | 이벤트 ID | EVT-2026-001 |
| event_time | 이벤트 발생 시각 | 2026-07-02 21:14:00 |
| user | 사용자 | hong |
| department | 부서 | 개발1팀 |
| action | 행위 | DRM_DECRYPT |
| file_name | 파일명 | test_result_summary.pdf |
| classification | 보안등급 | 대외비 |
| channel | 채널 | 외부메일 |
| approval_id | 승인번호 | APR-2026-001 |
| drm_decrypted | DRM 해제 여부 | Y/N |
| dlp_detected | DLP 탐지 여부 | Y/N |
| risk_level | 위험도 | high |
| status | 조치상태 | 확인필요 |

### 행위 유형

```text
FILE_EXPORT
USB_WRITE
EMAIL_ATTACHMENT
DRM_DECRYPT
NETWORK_TRANSFER
PRINT
```

### 탐지 규칙

```text
승인번호 없는 외부전송
승인번호 없는 DRM 해제
야간 시간대 대량 반출
USB 쓰기 이벤트 발생
개인메일 수신자 포함
보안등급 높은 파일 반출
반출 후 사후점검 미완료
DLP 탐지 이벤트 조치상태 미완료
```

### 위험도 기준

| 위험도 | 기준 |
|---|---|
| low | 단순 확인 필요 |
| medium | 승인 이력 확인 필요 |
| high | 반출통제 위반 가능성 또는 DRM/DLP 이벤트 |

### 출력 결과

```text
이상 이벤트 목록
위험도별 이벤트 수
사용자별 이벤트 수
부서별 이벤트 수
조치 대기 목록
```

---

## 3.6 Policy Checker Module

### 목적

자료반출 신청 또는 로그 이벤트가 사전 정의한 정책에 맞는지 판단합니다.

### 정책 구현 방식

기본 구현은 Python 조건문 기반으로 작성합니다.

선택 구현으로 OPA/Rego 또는 YAML 기반 정책 파일을 사용할 수 있습니다.

```text
기본: Python Rule Engine
선택: OPA/Rego
선택: Sigma-style YAML for log detection
```

### 정책 예시

```text
정책 1: 보안등급이 대외비 이상이면 승인자 필수
정책 2: 외부메일 반출은 승인번호 필수
정책 3: 개인메일 주소는 확인필요 처리
정책 4: DRM 해제 이벤트는 승인번호 필수
정책 5: 저장매체 반출은 회수예정일 필수
정책 6: 야간 반출은 추가검토 대상
정책 7: 사후점검 미완료 건은 월별 보고서 조치 필요 항목 포함
```

### 정책 판단 결과

```text
정상
확인필요
위험
반려대상
```

---

## 3.7 Monthly Report Module

### 목적

월별 저장매체, 자료반출, DLP/DRM 로그 점검 결과를 보고서 형태로 생성합니다.

### 보고서 포함 항목

```text
1. 월별 요약
2. 자료반출 신청/승인/반려 현황
3. 저장매체 발급/회수/미회수 현황
4. 노트북/보안매체 반출 점검 현황
5. DLP 이벤트 현황
6. DRM 해제 승인 누락 의심 건
7. 부서별 반출 건수
8. 조치 필요 건
9. 조치 완료 건
10. 개선 필요사항
```

### 출력 형식

```text
Markdown
CSV
Excel
선택적으로 PDF
```

---

## 4. 데이터 흐름

## 4.1 저장매체 관리 흐름

```text
저장매체 등록
  ▼
사용자 발급
  ▼
회수예정일 설정
  ▼
상태 모니터링
  ▼
회수 처리 또는 미회수 표시
  ▼
월별 보고서 반영
```

## 4.2 자료반출 승인 흐름

```text
자료반출 신청
  ▼
반출 목적·수단·보안등급 입력
  ▼
정책검사
  ▼
승인 / 반려 / 추가검토
  ▼
승인번호 생성
  ▼
반출완료 처리
  ▼
사후점검
  ▼
월별 보고서 반영
```

## 4.3 DLP/DRM 로그 점검 흐름

```text
Mock 로그 업로드 또는 로딩
  ▼
로그 파싱
  ▼
승인 이력과 매칭
  ▼
탐지 규칙 적용
  ▼
위험도 산정
  ▼
조치상태 기록
  ▼
월별 보고서 반영
```

## 4.4 월별 보고서 생성 흐름

```text
저장매체 데이터 집계
  +
자료반출 데이터 집계
  +
DLP/DRM 로그 집계
  ▼
조치 필요 건 추출
  ▼
Markdown 보고서 생성
  ▼
reports/monthly_security_report_sample.md 저장
```

---

## 5. 데이터 저장 설계

## 5.1 초기 MVP

초기 MVP는 CSV 파일을 기준으로 동작합니다.

```text
data/mock_media_inventory.csv
data/mock_laptop_export.csv
data/mock_export_requests.csv
data/mock_dlp_logs.csv
data/mock_drm_logs.csv
```

### 장점

```text
구현이 빠름
면접 시연이 쉬움
데이터 구조를 눈으로 확인 가능
GitHub에 샘플 데이터 포함 가능
```

## 5.2 확장 버전

확장 버전은 SQLite 또는 DuckDB를 사용합니다.

```text
local_database.db
```

### 장점

```text
검색/필터/집계 성능 개선
데이터 상태 변경 관리 용이
저장매체 발급/회수 이력 관리 가능
자료반출 승인상태 변경 이력 관리 가능
```

---

## 6. 보안 및 윤리 설계 원칙

## 6.1 Mock 데이터 전용

본 프로젝트는 실제 회사 데이터, 실제 보안로그, 실제 방산자료를 사용하지 않습니다.

```text
사용 가능: 가상 사용자, 가상 부서, 가상 파일명, 가상 로그
사용 금지: 실제 회사 내부자료, 실제 방산자료, 실제 DLP/DRM 로그, 실제 개인정보
```

## 6.2 공격 기능 제외

본 프로젝트는 공격 보안 도구가 아닙니다.

구현하지 않는 기능은 다음과 같습니다.

```text
DRM 우회
DLP 우회
실제 복호화
취약점 공격
악성코드 분석 또는 실행
실제 내부망 모방
회사 로고 또는 내부 UI 모방
```

## 6.3 직무 이해 중심

본 프로젝트의 목적은 방산기술보호 업무의 **통제·점검·증빙관리** 흐름을 이해하고 시연하는 것입니다.

---

## 7. 화면 설계

## 7.1 Page 1: Dashboard

```text
목적: 전체 보안운영 현황 요약
주요 구성: KPI 카드, 월별 추이, 부서별 집계, 위험 이벤트 목록
```

## 7.2 Page 2: Media Inventory

```text
목적: 저장매체 발급·회수 관리
주요 구성: 저장매체 목록, 신규 등록, 상태 변경, 미회수 필터
```

## 7.3 Page 3: Laptop Export Check

```text
목적: 노트북/보안매체 반출 점검
주요 구성: 체크리스트, 점검결과, 복귀점검 상태
```

## 7.4 Page 4: Export Approval

```text
목적: 자료반출 신청·승인 관리
주요 구성: 신청 목록, 승인/반려 처리, 승인번호, 사후점검 상태
```

## 7.5 Page 5: Log Review

```text
목적: DLP/DRM Mock 로그 점검
주요 구성: 로그 테이블, 탐지 결과, 위험도 필터, 조치상태
```

## 7.6 Page 6: Monthly Report

```text
목적: 월별 보안점검 보고서 생성
주요 구성: 집계 결과, 조치 필요 건, Markdown 보고서 생성
```

---

## 8. 폴더 구조

```text
defense-tech-protection-ops/
│
├─ app.py
├─ requirements.txt
├─ run_windows.bat
├─ README.md
│
├─ pages/
│  ├─ 1_dashboard.py
│  ├─ 2_media_inventory.py
│  ├─ 3_laptop_export_check.py
│  ├─ 4_export_approval.py
│  ├─ 5_log_review.py
│  └─ 6_monthly_report.py
│
├─ src/
│  ├─ database.py
│  ├─ media_service.py
│  ├─ laptop_check_service.py
│  ├─ export_service.py
│  ├─ log_analyzer.py
│  ├─ policy_checker.py
│  └─ report_generator.py
│
├─ data/
│  ├─ mock_media_inventory.csv
│  ├─ mock_laptop_export.csv
│  ├─ mock_export_requests.csv
│  ├─ mock_dlp_logs.csv
│  └─ mock_drm_logs.csv
│
├─ rules/
│  ├─ sigma_drm_without_approval.yml
│  ├─ sigma_usb_write_event.yml
│  └─ sigma_after_hours_export.yml
│
├─ reports/
│  └─ monthly_security_report_sample.md
│
├─ docs/
│  ├─ portfolio_summary.md
│  ├─ system_design.md
│  ├─ data_dictionary.md
│  └─ demo_script.md
│
└─ obsidian_vault/
   ├─ 00_직무분석.md
   ├─ 01_LIG_DA_정보보호활동.md
   ├─ 02_방산기술보호_자가진단표.md
   ├─ 03_저장매체관리.md
   ├─ 04_자료반출통제.md
   └─ 05_DLP_DRM_망연계_로그점검.md
```

---

## 9. 구현 우선순위

### 9.1 MVP 필수 기능

```text
1. Dashboard
2. 저장매체 관리
3. 자료반출 신청·승인 관리
4. DLP/DRM Mock 로그 점검
5. 월별 보고서 생성
```

### 9.2 2차 기능

```text
1. 노트북/보안매체 반출 체크리스트
2. CSV/Excel 다운로드
3. 승인정책 자동 점검
4. 조치상태 관리
5. Sigma-style 탐지 룰 문서화
```

### 9.3 선택 기능

```text
1. OPA/Rego 정책엔진 연동
2. PDF 보고서 출력
3. Docker 실행
4. MkDocs 문서 사이트
5. 시연 영상 제작
```

---

## 10. 시연 시 강조 포인트

면접 시연에서는 기술 스택보다 직무 흐름을 먼저 설명합니다.

```text
1. 이 시스템은 실제 회사 데이터가 아닌 Mock 데이터 기반입니다.
2. 저장매체 발급·회수와 미회수 관리를 구현했습니다.
3. 자료반출 신청·승인·사후점검 흐름을 구현했습니다.
4. DLP/DRM Mock 로그에서 승인번호 없는 반출과 DRM 해제 이벤트를 탐지합니다.
5. 월별 점검 결과를 보고서 형태로 자동 요약합니다.
```

마무리 문장:

> “이 프로젝트는 방산기술보호 직무의 저장매체 관리, 자료반출 승인, DLP/DRM 로그 점검, 월별 보고 업무를 이해하고 이를 가상 데이터 기반 운영 시스템으로 구조화한 포트폴리오입니다.”

---

## 11. 확장 가능성

향후 확장 가능한 기능은 다음과 같습니다.

```text
권한별 접근 제어
감사 로그 기록
승인 이력 변경 불가 처리
부서별 보안지표 대시보드
협력업체 자료반출 관리
보안교육 이수현황 관리
기술보호구역 출입 점검 Mock
문서보안 워터마크 이력 관리 Mock
```

---

## 12. 최종 요약

본 시스템의 핵심 설계 방향은 다음과 같습니다.

```text
외부 서버 배포가 아닌 로컬 실행형 웹앱
실제 데이터가 아닌 Mock 데이터 기반
공격 기능이 아닌 통제·점검·증빙관리 중심
저장매체·자료반출·DLP/DRM·월별보고 업무 직접 연결
면접 시연 가능한 작은 완성형 시스템
```

최종 목표는 단순 개발 결과물이 아니라, **방산기술보호 보안운영 직무 이해도를 증명하는 실무형 포트폴리오**를 만드는 것입니다.
