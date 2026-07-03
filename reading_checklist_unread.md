# 추가 파일 읽기 체크리스트

현재 폴더 변경 후 새로 확인된 미독 파일만 추적합니다.

- 기준 폴더: `C:\Users\Administrator\Downloads\defense-tech-protection-ops`
- 대상 파일 수: 14개
- 제외 파일: 기존에 읽은 문서 12개, `reading_checklist.md`, 이 체크리스트 파일

읽은 파일은 상태를 `- [x]`로 바꿔서 표시합니다.

## 읽기 규칙

- 한 파일씩 순서대로 읽습니다.
- 각 파일은 UTF-8 기준으로 처음부터 끝까지 읽습니다.
- 코드와 CSV도 중간 생략 없이 전체 구조와 모든 컬럼/행을 확인합니다.
- 파일을 읽기 전에 경로를 확인합니다.
- 파일을 읽은 뒤 이 체크리스트에서 해당 항목을 `[x]`로 바꿉니다.
- 파일 하나를 읽을 때마다 `읽음 / 파일명 / 총 줄 수 / 핵심 내용`만 짧게 보고합니다.
- 애매한 내용은 기억에 의존하지 않고 파일을 다시 열어 확인합니다.

## 추가 읽기 순서

- [x] 1. `requirements.txt`
  - 구분: Python 의존성
  - 현재 확인된 위치: `requirements.txt`
- [x] 2. `run_windows.bat`
  - 구분: Windows 실행 스크립트
  - 현재 확인된 위치: `run_windows.bat`
- [x] 3. `app.py`
  - 구분: Streamlit 메인 앱
  - 현재 확인된 위치: `app.py`
- [x] 4. `pages/1_dashboard.py`
  - 구분: 대시보드 화면 코드
  - 현재 확인된 위치: `pages/1_dashboard.py`
- [x] 5. `pages/2_media_inventory.py`
  - 구분: 저장매체 관리 화면 코드
  - 현재 확인된 위치: `pages/2_media_inventory.py`
- [x] 6. `pages/3_export_approval.py`
  - 구분: 자료반출 승인 화면 코드
  - 현재 확인된 위치: `pages/3_export_approval.py`
- [x] 7. `pages/4_log_review.py`
  - 구분: DLP/DRM 로그 점검 화면 코드
  - 현재 확인된 위치: `pages/4_log_review.py`
- [x] 8. `pages/5_monthly_report.py`
  - 구분: 월별 보고서 화면 코드
  - 현재 확인된 위치: `pages/5_monthly_report.py`
- [x] 9. `pages/6_laptop_export_check.py`
  - 구분: 노트북/보안매체 반출 점검 화면 코드
  - 현재 확인된 위치: `pages/6_laptop_export_check.py`
- [x] 10. `data/mock_media_inventory.csv`
  - 구분: 저장매체 Mock 데이터
  - 현재 확인된 위치: `data/mock_media_inventory.csv`
- [x] 11. `data/mock_laptop_export.csv`
  - 구분: 노트북/보안매체 반출 Mock 데이터
  - 현재 확인된 위치: `data/mock_laptop_export.csv`
- [x] 12. `data/mock_export_requests.csv`
  - 구분: 자료반출 신청·승인 Mock 데이터
  - 현재 확인된 위치: `data/mock_export_requests.csv`
- [x] 13. `data/mock_dlp_logs.csv`
  - 구분: DLP Mock 로그 데이터
  - 현재 확인된 위치: `data/mock_dlp_logs.csv`
- [x] 14. `data/mock_drm_logs.csv`
  - 구분: DRM Mock 로그 데이터
  - 현재 확인된 위치: `data/mock_drm_logs.csv`
