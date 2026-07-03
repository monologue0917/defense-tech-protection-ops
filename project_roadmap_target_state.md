# Defense-Tech Protection Ops Center — 남은 계획과 최종 목적지

> 문서 목적: Codex가 현재 프로젝트의 **최종 목표, 남은 작업, 우선순위, 품질 기준, 금지사항, 검증 기준**을 한 번에 이해하도록 만든 실행 로드맵  
> 대상 프로젝트: `defense-tech-protection-ops`  
> 목표 수준: MVP가 아닌 **Job-Ready Portfolio v1.0**  
> 대상 직무: LIG D&A 방산기술보호 / 보안운영 / 정보보호 관제 / 저장매체·자료반출 통제  
> 작성 기준: 지금까지 정리한 프로젝트 목표, 문서, Codex 작업 결과 보고, 공개 직무정보 기반  
> 중요한 전제: 이 문서는 **목표 상태와 작업 방향**을 정의한다. 실제 현재 코드 상태는 Codex가 repository를 직접 읽어서 확인해야 한다.

---

## 0. Codex에게 가장 먼저 알려야 할 것

Codex는 실제 repository의 코드를 직접 읽을 수 있다.  
따라서 이 문서는 “현재 코드가 반드시 이렇게 되어 있다”는 선언이 아니라, **프로젝트가 최종적으로 도달해야 할 목표 상태와 작업 순서**를 정의하는 지휘 문서다.

Codex는 작업 시작 시 항상 다음 순서로 판단한다.

```text
1. AGENTS.md를 먼저 읽는다.
2. 이 문서를 읽는다.
3. 실제 repository 파일을 읽는다.
4. 실제 코드 상태와 이 문서가 충돌하면 실제 코드 상태를 source of truth로 삼는다.
5. 다만 최종 목표와 품질 기준은 이 문서를 따른다.
6. 변경 전에는 discovery와 plan을 수행한다.
7. 검증 없이 완료 처리하지 않는다.
```

---

## 1. 최종 목적지 한 줄 정의

이 프로젝트의 최종 목적지는 다음이다.

> **방산기술보호 직무의 저장매체 관리, 자료반출 승인, 노트북/보안매체 반출 점검, DLP/DRM Mock 로그 점검, 문서중앙화/문서통제 개념, 월별 보고, 통제·증빙 매트릭스를 가상 데이터 기반으로 구현한 로컬 실행형 보안운영 포트폴리오.**

단순한 Streamlit 앱이 아니다.

최종적으로 면접관이 느껴야 하는 메시지는 다음이다.

> “이 지원자는 방산기술보호 직무가 무엇인지 이해했고, 실제 업무에서 필요한 승인·통제·점검·로그·증빙·보고 흐름을 구조화하고 구현해봤다.”

---

## 2. 이 프로젝트가 증명해야 하는 것

최종 프로젝트는 아래 7가지를 증명해야 한다.

```text
1. 직무 이해도
2. 보안운영 프로세스 이해
3. 자료반출·저장매체 통제 이해
4. DLP/DRM/망연계/문서중앙화 개념 이해
5. 보고서·증빙관리 능력
6. 코드 품질과 테스트/검증 습관
7. 면접에서 2~3분 안에 설명 가능한 완성도
```

---

## 3. 프로젝트 핵심 메시지

면접과 README에서 반복해서 전달해야 할 핵심 메시지는 이것이다.

```text
저는 방산기술보호 직무를 단순 보안장비 운영이 아니라,
기술자료가 외부로 나가는 모든 경로를 승인·통제·점검하고,
로그와 증빙을 남기는 보안운영 업무로 이해했습니다.

이 프로젝트는 그 업무를 가상 Mock 데이터 기반으로 구현한
로컬 실행형 방산기술보호 운영 대시보드입니다.
```

---

## 4. 현재까지 완료된 것으로 간주하는 범위

Codex 작업 결과 보고 기준으로 현재까지 완료된 범위는 다음과 같다.

```text
1차: 구조 정리
- src/dtpoc 패키지 구조 생성
- tests 생성
- scripts 생성
- requirements / pyproject / .gitignore 정리
- project_goal / tooling 문서 생성
- 기본 검증 통과

2차: 툴링/품질 게이트
- ruff, pytest, bandit, detect-secrets, pip-licenses, cyclonedx-bom 등 품질 도구 통합
- security_scan.py 생성
- dependency report / SBOM 생성
- check_all.py 통과
- Streamlit health check 통과

3차: Control Evidence Matrix
- data/mock_control_evidence_matrix.csv 생성
- pages/7_control_evidence_matrix.py 생성
- 관련 loader/schema/validator/test/script 업데이트
- Destiny ECM을 문서중앙화 개념 참조로 안전하게 반영
- 24개 테스트 통과
```

실제 완료 여부는 Codex가 repository에서 다시 확인해야 한다.

---

## 5. 현재 프로젝트의 이상적인 페이지 구성

최종 앱은 총 8개 화면으로 구성된다.

```text
0. app.py
   Home / Project Overview

1. pages/1_dashboard.py
   Security Ops Dashboard

2. pages/2_media_inventory.py
   Media Inventory Management

3. pages/3_export_approval.py
   Export Approval Management

4. pages/4_log_review.py
   DLP/DRM Log Review

5. pages/5_monthly_report.py
   Monthly Security Report

6. pages/6_laptop_export_check.py
   Laptop & Secure Media Export Check

7. pages/7_control_evidence_matrix.py
   Control Evidence Matrix
```

각 페이지는 “예쁜 화면”보다 먼저 **직무 스토리**가 있어야 한다.

---

## 6. 페이지별 최종 목적

### 6.1 Home / Project Overview

목적:

```text
프로젝트가 무엇인지 설명
Mock 데이터 원칙 고지
로컬 실행형임을 설명
전체 기능 흐름 제시
면접 시연 시작점 역할
```

최종 화면에 있어야 할 것:

```text
프로젝트명
직무 연결성 요약
Mock Data Only 배너
Local Execution 배지
주요 기능 카드
시연 흐름
품질 게이트 요약
```

---

### 6.2 Security Ops Dashboard

목적:

```text
전체 보안운영 현황을 한눈에 보여주는 첫인상 페이지
```

최종 화면에 있어야 할 것:

```text
저장매체 전체
미회수 매체
회수예정일 초과
자료반출 신청
승인 대기
DLP 이벤트
DRM 해제 이벤트
확인 필요 건
부서별 현황
확인 필요 이벤트 테이블
조치 대기 목록
```

성공 기준:

```text
면접관이 10초 만에 “보안운영 대시보드구나” 이해해야 한다.
```

---

### 6.3 Media Inventory Management

목적:

```text
저장매체 발급·회수·미회수·분실·폐기 상태를 관리하는 화면
```

최종 화면에 있어야 할 것:

```text
매체종류
관리번호
시리얼번호
사용자
부서
발급일
회수예정일
회수일
승인자
상태
점검결과
회수예정일 초과 필터
분실신고 필터
CSV 다운로드
```

직무 연결:

```text
저장매체 현황관리 및 발급/회수
전산매체 반출입 통제
월별 점검 증빙
```

---

### 6.4 Export Approval Management

목적:

```text
자료반출 신청·승인·반려·반출완료·사후점검 상태를 관리하는 화면
```

최종 화면에 있어야 할 것:

```text
신청번호
신청자
부서
반출수단
수신자
파일명
보안등급
반출목적
승인자
승인상태
승인번호
사후점검상태
승인번호 누락 탐지
개인메일 수신자 탐지
보안등급 자료 승인자 누락 탐지
```

직무 연결:

```text
자료반출 승인/통제
정보통신 보안 요청 승인
복호화 작업 지원
외부메일/망연계 반출 통제
```

---

### 6.5 Laptop & Secure Media Export Check

목적:

```text
노트북과 보안매체 반출 전후 보안점검 상태를 관리하는 화면
```

최종 화면에 있어야 할 것:

```text
반출자
부서
장비번호
장비종류
반출목적
반출일
복귀예정일
실제복귀일
보안자료 포함 여부
DRM 해제 요청 여부
저장매체 연결 이력
EDR 상태
승인자
점검결과
사후점검상태
```

직무 연결:

```text
노트북 및 보안매체 반출 점검
보안자료 포함 여부 확인
복귀 후 점검
```

---

### 6.6 DLP/DRM Log Review

목적:

```text
DLP/DRM Mock 로그와 자료반출 승인 이력을 대조해 확인 필요 이벤트를 식별하는 화면
```

최종 화면에 있어야 할 것:

```text
DLP 이벤트
DRM 이벤트
승인번호 누락
USB 쓰기 이벤트
개인메일 수신자
DRM 해제 이벤트
야간 대량 반출
위험도
조치상태
규칙ID
승인대장 대조 결과
```

직무 연결:

```text
정보보호 관제
월별 자료반출 로그 점검
DLP/DRM 로그 확인
복호화 작업 지원
```

---

### 6.7 Monthly Security Report

목적:

```text
월별 보안점검 결과를 증빙 가능한 Markdown 보고서로 생성하는 화면
```

최종 화면에 있어야 할 것:

```text
보고 월 선택
요약 KPI
저장매체 확인 필요 목록
자료반출 확인 필요 목록
DLP 확인 필요 목록
DRM 확인 필요 목록
부서별 현황
개선 필요사항
Markdown 다운로드
```

직무 연결:

```text
월별 자료반출 로그 점검
보안점검 결과 보고
파워포인트/보고자료 작성 역량
```

---

### 6.8 Control Evidence Matrix

목적:

```text
방산기술보호 통제항목과 Mock 증빙 데이터, 관련 화면, 현재 상태, 조치사항을 연결하는 감사/실태조사 대응형 화면
```

최종 화면에 있어야 할 것:

```text
통제영역
점검항목
통제목적
증빙데이터
관련화면
관련 Mock 데이터
현재상태
위험도
조치사항
담당역할
점검주기
실무 참조도구
구현범위
```

반드시 포함해야 할 통제영역:

```text
저장매체 관리
자료반출 승인
노트북/보안매체 반출 점검
DLP 로그 점검
DRM 로그 점검
망연계/외부메일 반출 통제
문서중앙화/문서통제
월별 보고/증빙관리
Mock Data Policy
품질 게이트/보안 스캔
오픈소스 라이선스/SBOM
신원조사/출입통제 이해
```

Destiny ECM 반영 원칙:

```text
설치하지 않는다.
복제하지 않는다.
내부 설정을 안다고 말하지 않는다.
공개 벤더 사례 기반 문서중앙화 개념 참조로만 표현한다.
문서 접근권한, 공유이력, 반출승인, 문서 사용이력 관리 개념으로만 반영한다.
```

---

## 7. 최종 코드 구조의 이상향

최종 코드는 페이지 파일 안에 모든 로직이 몰려 있으면 안 된다.

이상적인 구조:

```text
pages/*.py
→ UI orchestration만 담당

src/dtpoc/data/
→ CSV 로딩, 스키마, 검증

src/dtpoc/domain/
→ 규칙, 라벨, 지표 계산

src/dtpoc/reports/
→ 보고서 생성

src/dtpoc/ui/
→ 공통 UI 컴포넌트, CSS 스타일

scripts/
→ 검증, 보안스캔, 리포트 생성, 헬스체크

tests/
→ 규칙, 데이터로더, 스키마, 보고서, Control Evidence Matrix 테스트
```

페이지 파일은 다음 역할에 집중해야 한다.

```text
데이터 로드 호출
필터 UI
테이블 표시
차트 표시
공통 컴포넌트 호출
다운로드 버튼
```

비즈니스 로직은 가급적 `src/dtpoc`로 이동해야 한다.

---

## 8. 남은 큰 작업 단계

전체 남은 계획은 다음 순서가 이상적이다.

```text
4A. UI/UX Polish Foundation — 핵심 3페이지
4B. UI/UX Polish Completion — 나머지 페이지
5. Interview Packaging — README, screenshots, demo flow
6. Final QA Hardening — 전체 검증, 보안스캔, 링크/문서 정리
7. GitHub Ready Release — 최종 repo 정리, 태그, 제출용 ZIP
```

---

## 9. 4A 단계 — 핵심 3페이지 UI/UX Polish

### 목표

가장 중요한 3개 화면을 먼저 기업용 보안운영 대시보드처럼 보이게 만든다.

대상:

```text
pages/1_dashboard.py
pages/4_log_review.py
pages/3_export_approval.py
```

### 왜 이 3개가 먼저인가

```text
Dashboard:
첫인상

Log Review:
보안운영 전문성

Export Approval:
방산기술보호 직무 적합성
```

### 구현 방향

```text
공통 CSS 적용
KPI 카드 디자인 개선
위험도 배지 적용
상태 배지 적용
섹션 헤더 적용
테이블 가독성 개선
Mock 데이터 경고 유지
```

### 금지

```text
CSV 스키마 변경 금지
새 의존성 추가 금지
React/Node 도입 금지
전체 페이지 대규모 재작성 금지
```

### 완료 기준

```text
3개 페이지가 이전보다 훨씬 전문적으로 보임
기능은 동일하게 작동
검증 통과
Streamlit health check 통과
```

---

## 10. 4B 단계 — 나머지 페이지 UI/UX Polish

대상:

```text
app.py
pages/2_media_inventory.py
pages/5_monthly_report.py
pages/6_laptop_export_check.py
pages/7_control_evidence_matrix.py
```

### 목표

4A에서 만든 디자인 시스템을 전체 앱에 일관되게 적용한다.

### 각 페이지별 focus

```text
app.py:
프로젝트 소개와 시연 흐름이 명확해야 함

Media Inventory:
대장/현황관리 느낌 강화

Monthly Report:
감사보고서/점검보고서 느낌 강화

Laptop Export Check:
체크리스트/반출점검 느낌 강화

Control Evidence Matrix:
실태조사/감사대응형 증빙 매트릭스 느낌 강화
```

### 완료 기준

```text
8개 페이지 전체가 하나의 제품처럼 보임
Mock 데이터 경고 유지
위험/상태 배지 일관
KPI 카드 일관
테이블 가독성 개선
```

---

## 11. 5단계 — Interview Packaging

UI가 끝나면 면접용 패키징을 해야 한다.

### 11.1 README 최종화

README는 아래 내용을 포함해야 한다.

```text
프로젝트 한 줄 소개
직무 연결성
주요 기능
페이지별 설명
Mock 데이터 정책
실행 방법
품질 게이트
테스트 실행 방법
스크린샷
2분 시연 흐름
금지한 것
향후 확장
```

README의 최종 첫 문장은 다음 방향이 좋다.

```text
Defense-Tech Protection Ops Center는 방산기술보호 직무의 저장매체 관리, 자료반출 승인, DLP/DRM Mock 로그 점검, 월별 보고, 통제·증빙 매트릭스를 가상 데이터 기반으로 구현한 로컬 실행형 보안운영 포트폴리오입니다.
```

---

### 11.2 screenshots 폴더 구성

최종 스크린샷은 최소 8개가 필요하다.

```text
screenshots/01_home.png
screenshots/02_dashboard.png
screenshots/03_media_inventory.png
screenshots/04_export_approval.png
screenshots/05_log_review.png
screenshots/06_monthly_report.png
screenshots/07_laptop_export_check.png
screenshots/08_control_evidence_matrix.png
```

추가 가능:

```text
screenshots/09_quality_gate.png
screenshots/10_report_download.png
```

---

### 11.3 시연 영상

목표 길이:

```text
2분 ~ 3분
```

시연 순서:

```text
1. Home
2. Dashboard
3. Export Approval
4. DLP/DRM Log Review
5. Control Evidence Matrix
6. Monthly Report
```

시간이 부족하면 `Media Inventory`와 `Laptop Export Check`는 빠르게 언급만 해도 된다.

핵심 멘트:

```text
이 프로젝트는 실제 회사 데이터가 아닌 Mock 데이터 기반입니다.
방산기술보호 직무의 승인·통제·로그·증빙·보고 흐름을 구현했습니다.
```

---

### 11.4 PDF 포트폴리오

PDF는 필수는 아니지만 있으면 좋다.

권장 목차:

```text
1. 프로젝트 개요
2. 직무와의 연결성
3. 시스템 구조
4. 주요 화면
5. Mock 데이터 설계
6. DLP/DRM 로그 점검 규칙
7. Control Evidence Matrix
8. 품질 게이트
9. 면접 시연 흐름
10. 입사 후 기여 가능점
```

---

## 12. 6단계 — Final QA Hardening

최종 QA는 단순 실행 확인이 아니라, 제출 전 위험 제거 단계다.

### 반드시 통과해야 할 명령

```powershell
python -m compileall .
python scripts/validate_project.py
python scripts/smoke_check.py
pytest -q
ruff check src tests scripts
ruff format --check src tests scripts
python scripts/security_scan.py
python scripts/generate_dependency_reports.py
python scripts/check_all.py
python scripts/streamlit_health_check.py
```

### 확인해야 할 수동 체크

```text
8개 페이지 모두 열림
Mock 데이터 경고 보임
실제 회사명/로고 없음
실제 방산자료처럼 보이는 파일명 없음
DLP/DRM 우회처럼 보이는 표현 없음
Destiny ECM 설치/복제 표현 없음
README 실행법 맞음
스크린샷 경로 맞음
시연 흐름 자연스러움
```

---

## 13. 7단계 — GitHub Ready Release

최종 제출용 repo는 다음 조건을 만족해야 한다.

```text
루트 구조 깔끔함
불필요한 temp/ 없음
.venv 없음
__pycache__ 없음
빈 package-lock.json 정리 또는 명확히 reference 폴더로 분리
README 완성
AGENTS.md 존재
tests 통과
scripts 통과
screenshots 있음
Mock CSV 있음
SBOM 있음
라이선스 리포트 있음
```

GitHub description 예시:

```text
Defense technology protection operations portfolio built with Python Streamlit, Mock data, DLP/DRM log review, export approval workflows, and audit evidence mapping.
```

---

## 14. 최종 repo 구조 이상향

최종 구조는 다음과 같다.

```text
defense-tech-protection-ops/
├─ AGENTS.md
├─ README.md
├─ app.py
├─ requirements.txt
├─ requirements-dev.txt
├─ pyproject.toml
├─ run_windows.bat
├─ .gitignore
├─ .pre-commit-config.yaml
│
├─ src/
│  └─ dtpoc/
│     ├─ config.py
│     ├─ data/
│     ├─ domain/
│     ├─ reports/
│     ├─ ui/
│     └─ utils/
│
├─ pages/
│  ├─ 1_dashboard.py
│  ├─ 2_media_inventory.py
│  ├─ 3_export_approval.py
│  ├─ 4_log_review.py
│  ├─ 5_monthly_report.py
│  ├─ 6_laptop_export_check.py
│  └─ 7_control_evidence_matrix.py
│
├─ data/
│  ├─ mock_media_inventory.csv
│  ├─ mock_export_requests.csv
│  ├─ mock_dlp_logs.csv
│  ├─ mock_drm_logs.csv
│  ├─ mock_laptop_export.csv
│  └─ mock_control_evidence_matrix.csv
│
├─ docs/
│  ├─ project_goal.md
│  ├─ system_design.md
│  ├─ data_dictionary.md
│  ├─ control_evidence_matrix.md
│  ├─ real_world_tool_mapping.md
│  ├─ tooling_decision_matrix.md
│  ├─ environment_setup.md
│  ├─ security_quality_gate.md
│  ├─ quality_gate_report.md
│  ├─ uiux_implementation_plan.md
│  └─ demo_script.md
│
├─ reports/
│  └─ monthly_security_report_sample.md
│
├─ obsidian_vault/
│  ├─ 00_직무분석.md
│  ├─ 01_LIG_DA_정보보호활동.md
│  ├─ 02_방산기술보호_자가진단표.md
│  ├─ 03_저장매체관리.md
│  ├─ 04_자료반출통제.md
│  └─ 05_DLP_DRM_망연계_로그점검.md
│
├─ tests/
├─ scripts/
├─ screenshots/
└─ sbom/
```

---

## 15. 최종 품질 기준

최종 프로젝트는 아래 기준을 모두 만족해야 한다.

### 15.1 직무 적합성

```text
저장매체 관리 있음
자료반출 승인 있음
노트북/보안매체 반출 점검 있음
DLP/DRM 로그 점검 있음
월별 보고서 있음
Control Evidence Matrix 있음
문서중앙화 개념 있음
```

### 15.2 기술 완성도

```text
Streamlit 앱 실행됨
8개 페이지 열림
Mock CSV 로드됨
보고서 다운로드 가능
검증 스크립트 통과
테스트 통과
Ruff 통과
보안스캔 통과
SBOM 생성됨
라이선스 리포트 있음
```

### 15.3 코드 품질

```text
공통 로직은 src/dtpoc에 있음
페이지는 UI orchestration 중심
중복 규칙 최소화
테스트 있음
스키마 검증 있음
경고/예외 처리 명확
불필요한 의존성 없음
```

### 15.4 보안 윤리

```text
실제 데이터 없음
실제 방산자료 없음
실제 보안로그 없음
실제 상용 솔루션 연동 없음
공격/우회 기능 없음
Mock 데이터 원칙 명확
```

### 15.5 면접 설명성

```text
2분 시연 가능
README만 봐도 이해 가능
스크린샷으로 설명 가능
직무 연결성이 명확
질문 대비 답변 가능
```

---

## 16. Codex 작업별 우선순위

앞으로 Codex에게 줄 작업 순서는 반드시 이 순서를 따른다.

```text
1. 4A UI/UX Foundation
2. 4B Remaining UI/UX Polish
3. README/screenshots/demo packaging
4. Final QA hardening
5. GitHub release cleanup
```

단, 만약 4A 중 코드 품질이 깨지면 즉시 다음으로 돌아간다.

```text
REPAIR
```

---

## 17. 남은 작업 체크리스트

### 17.1 4A UI/UX Foundation

```text
[ ] docs/uiux_implementation_plan.md 업데이트
[ ] src/dtpoc/ui/styles.py 개선
[ ] src/dtpoc/ui/components.py 개선
[ ] pages/1_dashboard.py polish
[ ] pages/4_log_review.py polish
[ ] pages/3_export_approval.py polish
[ ] docs/uiux_polish_report.md 생성
[ ] 검증 통과
```

### 17.2 4B Remaining UI/UX Polish

```text
[ ] app.py polish
[ ] pages/2_media_inventory.py polish
[ ] pages/5_monthly_report.py polish
[ ] pages/6_laptop_export_check.py polish
[ ] pages/7_control_evidence_matrix.py polish
[ ] 검증 통과
```

### 17.3 Interview Packaging

```text
[ ] README 최종화
[ ] screenshots 8개 생성
[ ] demo_script.md 최종화
[ ] PDF 포트폴리오 선택 생성
[ ] 시연 영상 대본 확정
[ ] 검증 통과
```

### 17.4 Final QA

```text
[ ] compileall 통과
[ ] validate_project 통과
[ ] smoke_check 통과
[ ] pytest 통과
[ ] ruff 통과
[ ] security_scan 통과
[ ] dependency reports 생성
[ ] check_all 통과
[ ] streamlit health check 통과
[ ] 전체 페이지 수동 확인
```

### 17.5 GitHub Release

```text
[ ] 불필요한 temp/ 제거
[ ] .venv 제거
[ ] __pycache__ 제거
[ ] README 링크 확인
[ ] screenshots 링크 확인
[ ] GitHub repo description 작성
[ ] 최종 ZIP 또는 release artifact 생성
```

---

## 18. 면접 시연 최종 흐름

최종 시연은 이 순서가 가장 좋다.

```text
1. Home
   프로젝트 개요와 Mock 데이터 원칙

2. Dashboard
   전체 보안운영 현황

3. Export Approval
   자료반출 승인/통제 흐름

4. DLP/DRM Log Review
   승인번호와 로그 대조

5. Control Evidence Matrix
   통제항목과 증빙 데이터 연결

6. Monthly Report
   월별 점검보고서 생성
```

보조로 언급:

```text
Media Inventory
Laptop Export Check
Quality Gate / SBOM / License Report
```

---

## 19. 면접에서 반드시 말해야 할 문장

```text
실제 회사 데이터나 방산자료는 사용할 수 없기 때문에,
전부 Mock 데이터로 구성했습니다.

하지만 저장매체 관리, 자료반출 승인, DLP/DRM 로그 점검,
월별 보고, 통제·증빙 매트릭스라는 업무 흐름은
방산기술보호 직무와 직접 연결되도록 설계했습니다.
```

```text
Destiny ECM은 공개 사례 기준으로 문서중앙화 개념을 참고했을 뿐,
실제 제품을 설치하거나 복제하지 않았습니다.
문서 접근권한, 공유 이력, 반출 승인, 문서 사용 이력을
통제 계층으로 이해하고 Control Evidence Matrix에 반영했습니다.
```

```text
이 프로젝트는 기능 구현뿐 아니라 pytest, ruff, bandit,
detect-secrets, SBOM, 라이선스 리포트까지 포함해
보안 포트폴리오답게 품질 게이트를 구성했습니다.
```

---

## 20. 하면 안 되는 최종 방향

아래 방향으로 가면 프로젝트가 산만해진다.

```text
React/Next.js로 전환
Docker 배포 중심으로 전환
실제 보안 솔루션 설치
Wazuh/SIEM 구축
모의해킹 도구 추가
취약점 공격 자동화
DRM 해제/우회 기능
DLP 우회 테스트
무기체계 이미지 사용
LIG 로고 사용
실제 내부 시스템처럼 보이게 만들기
```

이 프로젝트의 강점은 “큰 툴을 많이 설치했다”가 아니라:

```text
방산기술보호 업무 흐름을 정확히 이해하고,
Mock 데이터로 안전하게 구현하고,
증빙/보고/품질 게이트까지 갖췄다.
```

이것이다.

---

## 21. Codex에게 맡길 때의 기준

Codex는 실제 코드를 가장 잘 볼 수 있다.  
따라서 이 문서를 읽은 뒤 Codex는 다음 원칙으로 작업해야 한다.

```text
실제 코드 상태가 이 문서와 다르면 실제 코드 상태를 먼저 보고한다.
목표 상태는 이 문서를 따른다.
작업 전 AGENTS.md를 읽는다.
작업 전 discovery를 한다.
중간에 의문이 있으면 schema나 architecture를 바꾸지 말고 질문한다.
검증 없이 완료 처리하지 않는다.
```

---

## 22. 최종 이상향

최종 이상향은 다음과 같다.

> GitHub README를 본 사람이 1분 안에 프로젝트 목적을 이해하고,  
> 앱을 실행한 사람이 3분 안에 방산기술보호 업무 흐름을 이해하며,  
> 면접관이 5분 안에 “이 지원자는 보안운영과 방산기술보호 직무를 공부하고 구현해봤다”고 판단할 수 있는 상태.

이 프로젝트는 개발자용 toy app이 아니다.

이 프로젝트의 최종 정체성은:

```text
Defense Technology Protection
Security Operations
Evidence Management
Mock Data Governance
Audit-Ready Portfolio
```

이다.

---

## 23. 다음 즉시 작업

현재 다음 즉시 작업은 다음이다.

```text
4A. UI/UX Polish Foundation — Design System + Core 3 Pages
```

대상:

```text
pages/1_dashboard.py
pages/4_log_review.py
pages/3_export_approval.py
src/dtpoc/ui/components.py
src/dtpoc/ui/styles.py
docs/uiux_implementation_plan.md
docs/uiux_polish_report.md
```

이 작업이 끝나면 다음은:

```text
4B. Remaining UI/UX Polish
```

그다음:

```text
Interview Packaging
```

그다음:

```text
Final QA and GitHub Release
```

---

## 24. 최종 완료 정의

프로젝트는 아래 조건을 만족할 때 “완료”로 본다.

```text
[ ] 8개 Streamlit 페이지 정상 실행
[ ] 모든 Mock CSV 로드 정상
[ ] Control Evidence Matrix 정상
[ ] 월별 보고서 다운로드 정상
[ ] UI가 기업용 보안운영 콘솔 수준
[ ] README 완성
[ ] screenshots 8개 이상
[ ] demo_script 완성
[ ] tests 통과
[ ] ruff 통과
[ ] security_scan 통과
[ ] dependency report 생성
[ ] SBOM 생성
[ ] streamlit health check 통과
[ ] 실제 데이터 없음
[ ] 실제 방산자료 없음
[ ] 실제 보안로그 없음
[ ] 실제 상용도구 설치 없음
[ ] 면접 2~3분 시연 가능
```

이 조건을 만족하면, 이 프로젝트는 **Job-Ready Portfolio v1.0**으로 간주한다.
