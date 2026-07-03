# Defense-Tech Protection Ops Center

> 방산기술보호 / 보안운영 직무를 위한 Job-Ready Portfolio v1.0입니다. 저장매체 관리, 자료반출 승인, 노트북/보안매체 반출 점검, DLP/DRM Mock 로그 점검, 월별 보안점검 보고, 통제·증빙 매트릭스를 가상 데이터 기반 로컬 Streamlit 앱으로 구현했습니다.

![Status](https://img.shields.io/badge/status-job_ready_portfolio-blue)
![Data](https://img.shields.io/badge/data-mock_only-green)
![Runtime](https://img.shields.io/badge/runtime-local_streamlit-lightgrey)

## 핵심 원칙

- 모든 데이터는 `data/` 폴더의 Mock CSV입니다.
- 실제 회사 데이터, 실제 방산자료, 실제 보안로그를 사용하지 않습니다.
- 실제 회사 로고, 내부 시스템 명칭, 내부망처럼 보이는 브랜딩을 사용하지 않습니다.
- Destiny ECM, DLP, DRM, EDR/EPP, MDM, NAC, 망연계 시스템 등 실제 상용 보안제품을 설치하거나 복제하지 않습니다.
- 공개 자료에서 확인되는 도구와 업무는 문서중앙화, 문서 접근통제, 반출 승인, 로그 점검, 증빙관리 같은 운영 개념으로만 표현합니다.

## 직무 적합성

| 직무 흐름 | 구현 화면 | Mock 증빙 |
|---|---|---|
| 저장매체 발급·회수 관리 | Media Inventory Management | `mock_media_inventory.csv` |
| 자료반출 신청·승인 관리 | Export Approval Management | `mock_export_requests.csv` |
| 노트북/보안매체 반출 점검 | Laptop & Secure Media Export Check | `mock_laptop_export.csv` |
| DLP/DRM 로그 점검 | DLP/DRM Log Review | `mock_dlp_logs.csv`, `mock_drm_logs.csv` |
| 월별 보안점검 보고 | Monthly Security Report | Markdown report output |
| 실태조사/감사 증빙관리 | Control Evidence Matrix | `mock_control_evidence_matrix.csv` |

면접 설명용 한 줄:

> 저는 방산기술보호 직무의 저장매체 관리, 자료반출 승인, 노트북/보안매체 반출 점검, DLP/DRM Mock 로그 점검, 월별 보안점검 보고, 통제 증빙관리 흐름을 이해했고 이를 가상 데이터 기반 로컬 보안운영 시스템으로 구현했습니다.

## 주요 화면

| 화면 | 파일 | 설명 |
|---|---|---|
| Home / Project Overview | `app.py` | 프로젝트 목적, Mock data policy, 기능 요약, 시연 흐름 |
| Security Ops Dashboard | `pages/1_dashboard.py` | 전체 운영 지표와 확인 필요 항목 요약 |
| Media Inventory Management | `pages/2_media_inventory.py` | 저장매체 발급, 회수, 미회수, 초과, 분실 관리 |
| Export Approval Management | `pages/3_export_approval.py` | 자료반출 신청, 승인번호, 수신처, 사후점검 관리 |
| DLP/DRM Log Review | `pages/4_log_review.py` | Mock 로그 기반 이상징후 및 승인번호 대조 |
| Monthly Security Report | `pages/5_monthly_report.py` | 월별 Markdown 보안점검 보고서 생성 |
| Laptop & Secure Media Export Check | `pages/6_laptop_export_check.py` | 반출 전후 점검, EDR 상태, DRM 해제 요청 확인 |
| Control Evidence Matrix | `pages/7_control_evidence_matrix.py` | 통제항목, 증빙데이터, 관련화면, 위험도, 조치사항 매핑 |

## 실행 방법

Windows에서 가장 간단한 실행:

```powershell
scripts\bootstrap_windows.bat
streamlit run app.py
```

직접 실행:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
python -m pip install -e .
streamlit run app.py
```

브라우저 주소:

```text
http://localhost:8501
```

## 품질 검증

전체 검증:

```powershell
python scripts\check_all.py
python scripts\streamlit_health_check.py
```

개별 검증:

```powershell
python -m compileall .
python scripts\validate_project.py
python scripts\smoke_check.py
pytest -q
ruff check src tests scripts
ruff format --check src tests scripts
python scripts\security_scan.py
python scripts\generate_dependency_reports.py
```

현재 품질 게이트:

- `pytest -q`: 24 tests passed.
- `ruff check src tests scripts`: passed.
- `ruff format --check src tests scripts`: passed.
- `security_scan.py`: Bandit passed, detect-secrets passed, pip-audit advisory-skipped when the portable Python runtime lacks `venv`.
- `generate_dependency_reports.py`: `docs/dependency_licenses.md` and `sbom/cyclonedx.json` generated.
- `streamlit_health_check.py`: HTTP 200 verified on local Streamlit.

## 프로젝트 구조

```text
defense-tech-protection-ops/
├─ app.py
├─ README.md
├─ requirements.txt
├─ requirements-dev.txt
├─ pyproject.toml
├─ run_windows.bat
├─ data/
├─ docs/
├─ pages/
├─ reports/
├─ scripts/
├─ src/dtpoc/
├─ tests/
├─ obsidian_vault/
├─ screenshots/
└─ sbom/
```

## 2~3분 시연 흐름

1. Home에서 프로젝트 목적과 Mock data policy를 먼저 설명합니다.
2. Dashboard에서 저장매체, 자료반출, DLP/DRM 현황을 요약합니다.
3. Export Approval에서 승인번호, 수신처, 사후점검 기반 반출 통제를 설명합니다.
4. DLP/DRM Log Review에서 승인번호 누락, 개인메일, USB 쓰기, DRM 해제 점검을 보여줍니다.
5. Control Evidence Matrix에서 점검항목과 증빙 데이터, 관련 화면, 조치 필요사항을 연결합니다.
6. Monthly Report에서 월별 보고서 생성과 다운로드를 보여줍니다.

## 스크린샷

최종 제출용 스크린샷은 `screenshots/` 폴더에 저장합니다.

![Home](screenshots/01_home.png)

![Security Ops Dashboard](screenshots/02_dashboard.png)

```text
01_home.png
02_dashboard.png
03_media_inventory.png
04_export_approval.png
05_log_review.png
06_monthly_report.png
07_laptop_export_check.png
08_control_evidence_matrix.png
```

## 제외한 것

이 프로젝트는 포트폴리오이며 운영 시스템이 아닙니다. 따라서 아래 항목은 설치하거나 구현하지 않습니다.

- 실제 Destiny ECM 설치/복제/연동
- 실제 DLP/DRM/EDR/EPP/MDM/NAC/SIEM/XDR/망연계 시스템 설치
- 실제 보안로그 수집
- 실제 방산자료 처리
- 실제 회사 내부자료 처리
- Node/npm, React, Next.js, Electron, Tauri, Docker 전환
- 공격, 우회, 악성코드, 크리덴셜, 탐지회피 기능

## 향후 확장

- Control Evidence Matrix와 보고서 사이의 자동 링크 강화
- Sigma-style YAML 규칙 예시 추가
- OPA/Rego 정책 개념 문서화
- 스크린샷 자동화와 포트폴리오 PDF 생성
- GitHub Actions 기반 품질 게이트 자동화
