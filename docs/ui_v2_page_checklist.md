# UI v2 Page Checklist

작성일: 2026-07-03
브랜치: `ui-v2-prep`
상태: UI v2 페이지 적용 완료, `main` 병합 전 검토 대기

## 공통 기준

모든 화면은 아래 기준을 유지한다.

```text
[x] Mock data notice 유지
[x] 페이지 제목/부제목 v2 헤더 적용
[x] KPI 카드 v2 적용
[x] 섹션 제목 계층 통일
[x] 필터 영역이 오류/위험처럼 보이지 않게 정리
[x] 표는 dense하지만 읽기 쉽게 유지
[x] 위험/상태 배지 색상 일관성 유지
[x] 한국어 라벨 유지
[x] 실제 회사/방산/보안 데이터처럼 오해될 표현 없음
[x] 실제 보안도구 설치/연동처럼 보이는 표현 없음
[x] AppTest 렌더링 예외 없음
```

## 페이지별 완료 상태

| Page | UI v2 Status | 주요 적용 내용 |
|---|---|---|
| Home / Project Overview | 완료 | 프로젝트 목적, 직무 적합성, 운영 흐름, 기능 카드 재구성 |
| Security Ops Dashboard | 완료 | KPI, 이슈 큐, 차트/표 계층, 감사 대응 관점 강화 |
| Media Inventory Management | 완료 | 필터 패널, 저장매체 상태 KPI, 표 가독성 개선 |
| Export Approval Management | 완료 | 신청-검토-승인-반출-사후점검 흐름 강조 |
| DLP/DRM Log Review | 완료 | DLP/DRM 이슈 카드, 위험 배지, 로그 표 구조 개선 |
| Monthly Security Report | 완료 | 보고서 생성 패널, 월별 요약, 미리보기/다운로드 정리 |
| Laptop & Secure Media Export Check | 완료 | 반출 가능/점검 필요 흐름과 점검 기준 가시화 |
| Control Evidence Matrix | 완료 | 통제 항목-증빙 데이터-관련 화면 매핑 구조 개선 |

## 스크린샷 체크리스트

UI v2 적용 후 아래 스크린샷을 재생성했다.

```text
[x] screenshots/01_home.png
[x] screenshots/02_dashboard.png
[x] screenshots/03_media_inventory.png
[x] screenshots/04_export_approval.png
[x] screenshots/05_log_review.png
[x] screenshots/06_monthly_report.png
[x] screenshots/07_laptop_export_check.png
[x] screenshots/08_control_evidence_matrix.png
```

스크린샷 검수 기준:

```text
[x] 첫 화면에서 제목과 핵심 카드가 잘 보임
[x] 왼쪽 메뉴가 한국어 중심으로 정돈됨
[x] 필터가 과하게 붉거나 오류처럼 보이지 않음
[x] Mock data notice가 보임
[x] 텍스트가 겹치지 않음
[x] 카드 높이가 과도하게 늘어나지 않음
[x] 표가 너무 답답하지 않음
[x] 위험/상태 색상이 의미 있게 보임
```

## 최종 검증 체크리스트

```text
[x] python -m compileall src app.py pages
[x] pytest -q
[x] ruff check src tests scripts app.py pages
[x] ruff format --check src tests scripts app.py pages
[x] python scripts/check_all.py
[x] python scripts/streamlit_health_check.py
[x] Streamlit AppTest render check for app.py and all 7 pages
[x] python scripts/capture_screenshots.py
```

## 주의사항

```text
[x] main 브랜치는 병합하지 않음
[x] CSV 스키마 변경 없음
[x] 실제 회사/방산/보안 로그 데이터 사용 없음
[x] React/Next.js/Node/npm/Docker 전환 없음
[x] Destiny ECM, DLP, DRM, EDR, MDM, NAC, SIEM 실제 연동 주장 없음
```

## 다음 단계

`ui-v2-prep` 브랜치에서 화면을 직접 검토한 뒤, 사용자가 명시적으로 승인할 때만 `main` 병합을 진행한다.
