# UI v2 Execution Plan

## 현재 판단

현재 앱은 기능과 포트폴리오 구조는 강하지만, 시각적으로는 아직 `Streamlit 기본 화면을 정돈한 수준`이다.

UI v2는 새 기능 개발이 아니다.

목표는 다음이다.

```text
기능 유지
데이터 로직 유지
CSV 스키마 유지
Streamlit 유지
디자인 시스템 재정의
페이지별 화면 위계 개선
스크린샷용 첫인상 강화
```

## 작업 방식 결론

페이지별로 바로 뜯지 않는다.

순서는 다음이 최선이다.

1. 디자인 토큰과 테마
2. 공통 컴포넌트
3. 내비게이션과 앱 크롬
4. 핵심 3개 페이지
5. 나머지 페이지
6. 스크린샷 재생성
7. 검증과 GitHub 저장

이유:

- 페이지별로 먼저 고치면 디자인이 다시 섞인다.
- Streamlit 기본 UI는 공통 CSS에서 많은 부분을 제어할 수 있다.
- KPI 카드, 배지, 섹션 헤더, 필터 패널을 먼저 고치면 모든 페이지 품질이 동시에 올라간다.
- 홈/대시보드/증빙 매트릭스가 포트폴리오 첫인상을 좌우한다.

## 산출 문서 전략

문서는 3개로 나눈다.

| 문서 | 역할 |
|---|---|
| `docs/ui_v2_reference_synthesis.md` | 다운받은 디자인 레퍼런스 해석과 적용/비적용 기준 |
| `docs/ui_v2_execution_plan.md` | 실제 작업 순서와 기술 전략 |
| `docs/ui_v2_page_checklist.md` | 페이지별 개선 체크리스트와 검수 기준 |

추가로 루트 `DESIGN.md`는 최종 디자인 헌법으로 유지한다.

## 기술 선택

### 사용할 것

| 항목 | 사용 방식 |
|---|---|
| `.streamlit/config.toml` | 기본 테마, primary color, 배경, 폰트 설정 |
| `src/dtpoc/ui/styles.py` | 전역 CSS v2, Streamlit 기본 요소 보정 |
| `src/dtpoc/ui/components.py` | KPI, 배지, 헤더, 필터 패널, 섹션, 테이블 설명 컴포넌트 |
| `streamlit-option-menu` | 메뉴 실험 또는 한국어 내비게이션 개선 |
| `streamlit-shadcn-ui` | 일부 카드/배지/버튼 실험, 단 안정성 확인 후 제한 적용 |
| 생성 이미지 | 홈 화면 또는 README용 히어로 이미지 후보, 필요할 때만 사용 |

### 신중하게 쓸 것

| 항목 | 이유 |
|---|---|
| `streamlit-shadcn-ui` | 예쁘지만 커스텀 컴포넌트라 렌더링/버전 리스크 확인 필요 |
| 이미지 생성 | 잘못 쓰면 보안 포트폴리오가 마케팅 페이지처럼 보일 수 있음 |
| 강한 다크 UI | 해커툴 느낌으로 오해될 수 있음 |
| 큰 히어로 | 업무 시스템보다 랜딩페이지처럼 보일 수 있음 |

### 쓰지 않을 것

```text
React
Next.js
Node/npm
Docker
Electron
Tauri
실제 DLP/DRM/EDR/MDM/NAC 도구
실제 Destiny ECM 설치 또는 복제
실제 회사 로고
실제 회사/방산/보안 데이터
```

## 디자인 시스템 v2 구조

### 색상

기본:

```text
Background: cool gray
Surface: white
Surface soft: blue-gray
Primary: enterprise blue
Deep: navy
Text: near-black navy
Muted: slate blue-gray
Success: green
Warning: amber
Danger: red
Evidence warm: very light warm gray
```

방향:

- 전체는 밝게 유지한다.
- 사이드바와 일부 헤더만 네이비를 쓴다.
- danger red는 실제 위험/반려/분실/확인필요에만 쓴다.
- 필터 선택 chip은 현재처럼 빨갛게 보이면 안 된다.
- Mastercard식 따뜻함은 보고서/증빙 카드에만 약하게 쓴다.

### 타이포그래피

방향:

- 영문/한글 혼용을 줄이고 한국어 우선 라벨로 정리한다.
- 대제목은 조금 줄이고, 섹션 제목은 더 정돈한다.
- 페이지별로 `H1 > section > card label > table` 위계가 분명해야 한다.
- 버튼/필터/배지 텍스트가 부모 박스에서 넘치지 않아야 한다.

### 컴포넌트

v2에서 만들거나 개선할 공통 컴포넌트:

```text
render_app_shell()
render_sidebar_nav()
render_page_header_v2()
render_mock_data_notice_v2()
render_kpi_card_v2()
render_kpi_grid_v2()
render_status_badge_v2()
render_risk_badge_v2()
render_section_title_v2()
render_filter_panel_start/end 또는 render_filter_panel()
render_table_caption()
render_evidence_panel()
render_report_preview_panel()
render_action_note()
```

단, 한 번에 너무 많은 함수를 만들지 않는다.

최소 1차:

```text
page header
mock notice
kpi card/grid
badge
section title
filter panel style
table style
```

### 내비게이션

현재 문제:

- 사이드바 메뉴가 영어 소문자라 덜 완성돼 보인다.
- 본문은 한국어인데 메뉴는 영어라 일관성이 떨어진다.

v2 방향:

```text
홈
운영 대시보드
저장매체 관리
자료반출 승인
DLP/DRM 로그 점검
월별 보안점검 보고서
노트북/보안매체 반출 점검
통제·증빙 매트릭스
```

가능하면 `streamlit-option-menu`로 실험한다.

실패하거나 어색하면:

- Streamlit 기본 사이드바를 CSS로 개선한다.
- page file 이름은 유지한다.
- 메뉴 표시만 한국어화한다.

## 페이지 작업 순서

### 0단계: 기준선 고정

작업 전:

```text
git status
python scripts/check_all.py
현재 스크린샷 백업 확인
```

### 1단계: 전역 스타일 v2

수정 대상:

```text
.streamlit/config.toml
src/dtpoc/ui/styles.py
src/dtpoc/ui/components.py
```

목표:

- 전체 배경, sidebar, block-container, header, cards, badges, tabs, dataframes, inputs, select/multiselect를 정리한다.
- 필터 선택 chip 빨간색 문제를 해결한다.
- Streamlit 기본 Deploy 버튼은 숨기기 어려우면 무리하지 않는다.

검증:

```text
python -m compileall .
python -m pytest -q
streamlit_health_check
```

### 2단계: Home

이유:

- GitHub/면접관이 처음 보는 화면.
- 현재는 설명형 문서 느낌이 강함.

개선:

- 포트폴리오 핵심 메시지 3초 안에 전달.
- `운영 흐름` 카드: 저장매체 → 자료반출 → 로그점검 → 보고서 → 증빙.
- Mock data 정책을 명확하되 덜 투박하게.
- 직무 적합성 요약을 상단에 배치.

### 3단계: Dashboard

이유:

- 첫인상 핵심 페이지.
- 현재 KPI는 좋지만 더 정돈 가능.

개선:

- KPI 카드 밀도와 색 의미 정리.
- 데이터 로드 상태를 더 작고 보조적인 블록으로 이동.
- 확인 필요 항목을 issue queue처럼 보이게.
- 차트와 표의 시각 위계 정리.

### 4단계: Control Evidence Matrix

이유:

- 프로젝트 차별점.
- 방산기술보호/감사 대응 포트폴리오의 핵심.

개선:

- 증빙 매핑을 `audit coverage board`처럼 보이게.
- 필터 패널 정리.
- control detail을 카드/패널화.
- Destiny ECM은 개념 참조만, 설치/복제처럼 보이지 않게 주의.

### 5단계: Log Review

이유:

- 보안운영 직무 느낌을 가장 직접적으로 보여줌.

개선:

- DLP/DRM 탭 구조 정리.
- REVIEW_REQUIRED, HIGH 같은 배지를 더 전문적으로 표시.
- 승인번호 누락, 개인메일, USB 쓰기, DRM 해제 등 탐지 신호를 issue cards로 정리.
- 로그 테이블은 dense하지만 읽기 좋게.

### 6단계: Export Approval

이유:

- 방산기술보호 자료반출 승인 흐름 설명에 중요.

개선:

- 신청/검토/승인/반출/사후점검 흐름을 명확한 stage로 표현.
- Mock 신규 신청 폼은 실제 처리 시스템처럼 오해되지 않게 `Mock` 맥락 유지.
- 승인정책 예시는 너무 아래로 묻히지 않게 정리.

### 7단계: Media Inventory + Laptop Export

이유:

- 데이터가 많고 필터가 복잡해서 UI 개선 효과가 큼.

개선:

- KPI는 현재보다 더 compact.
- 필터는 control panel 스타일.
- 상태/위험 배지 일관화.
- 폼 영역은 `Mock input panel`로 분리.

### 8단계: Monthly Report

이유:

- 제출/면접에서 보고서 생성 기능은 강점.

개선:

- 보고 월 선택과 요약 KPI를 더 report-builder처럼.
- Markdown 미리보기 패널을 보고서 카드처럼.
- 다운로드 버튼을 명확하게.

### 9단계: 스크린샷 재생성

대상:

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

검수 기준:

- 첫 화면에서 내용이 잘리지 않아야 함.
- 카드 텍스트가 넘치지 않아야 함.
- 필터가 빨간 오류처럼 보이지 않아야 함.
- Mock data notice가 유지되어야 함.
- 데이터 테이블이 너무 장난감처럼 보이면 안 됨.

### 10단계: 최종 검증과 병합 판단

검증:

```text
python scripts/check_all.py
python scripts/streamlit_health_check.py
8개 페이지 AppTest 렌더링
스크린샷 눈검수
git diff 확인
```

병합 기준:

- 현재 v1.0 RC보다 확실히 예쁠 것.
- 기능/데이터/테스트가 깨지지 않을 것.
- 과한 브랜드/마케팅 느낌이 없을 것.
- 면접관이 “업무 흐름을 이해했다”고 느낄 것.

## 리스크와 대응

| 리스크 | 대응 |
|---|---|
| Streamlit CSS selector가 버전에 따라 깨짐 | CSS를 과하게 세밀하게 타겟하지 않고 공통 class 중심으로 설계 |
| `streamlit-shadcn-ui`가 AppTest에서 불안정 | 핵심 UI는 직접 CSS/HTML 컴포넌트로 유지하고 shadcn은 보조 실험만 |
| UI가 예뻐졌지만 업무성이 약해짐 | 모든 페이지에 운영 관점/점검 관점 문구 유지 |
| 다크/네온/해커 느낌으로 흐름 | 라이트 엔터프라이즈 대시보드 원칙 유지 |
| 페이지별 스타일이 다시 섞임 | 공통 컴포넌트 먼저, 페이지는 나중 |
| 한국어/영어 혼용이 지저분함 | 메뉴와 주요 제목은 한국어 우선, 영문은 업무 약어만 |
| 스크린샷 기준으로만 예쁘고 실제 조작이 불편 | 필터, 탭, 다운로드 버튼 렌더링 테스트 유지 |

## 최종 성공 기준

UI v2 완료 후 기대 점수:

```text
현재 UI: 82점
UI v2 목표: 90점 이상
기능/직무 적합성: 유지
포트폴리오 첫인상: 강화
Streamlit 기본 냄새: 크게 감소
```

최종 판정 문장:

> 이 앱은 Streamlit 기반이지만, 기본 예제 화면이 아니라 기업용 보안운영·감사 대응 포트폴리오 화면처럼 보인다.
