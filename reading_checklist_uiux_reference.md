# UI/UX 레퍼런스 폴더 읽기 체크리스트

`UI,UX 레퍼런스 그냥 레퍼런스임!!` 폴더 안의 파일을 상세히 파악하기 위한 체크리스트입니다.

- 기준 폴더: `C:\Users\Administrator\Downloads\defense-tech-protection-ops\UI,UX 레퍼런스 그냥 레퍼런스임!!`
- 대상 파일 수: 21개
- 성격: 현재 프로젝트에 바로 적용하는 코드가 아니라 UI/UX 참고용 레퍼런스
- 목적: 화면 구성, 컴포넌트 구조, 데이터 표현 방식, 스타일 톤, UX 흐름을 빠짐없이 파악

읽은 파일은 상태를 `- [x]`로 바꿔서 표시합니다.

## 읽기 규칙

- 한 파일씩 순서대로 읽습니다.
- 각 파일은 UTF-8 기준으로 처음부터 끝까지 원문 전체를 읽습니다.
- TypeScript, TSX, CSS, JSON, HTML, Markdown 모두 생략 없이 확인합니다.
- `package-lock.json`처럼 긴 파일은 줄 범위를 나눠서 끝까지 읽습니다.
- 각 파일을 읽기 전에 실제 경로가 존재하는지 확인합니다.
- 읽은 뒤에는 이 체크리스트에서 해당 항목을 `[x]`로 바꿉니다.
- 파일 하나를 읽을 때마다 `읽음 / 파일명 / 총 줄 수 / 핵심 내용`만 짧게 보고합니다.
- UI/UX 레퍼런스는 참고용이므로, 기존 Streamlit 프로젝트 구조와 섞어 적용하지 않습니다.
- 나중에 적용 방향을 말할 때는 레퍼런스에서 본 요소와 우리 프로젝트에 실제로 반영할 요소를 구분합니다.
- 애매한 내용은 기억에 의존하지 않고 파일을 다시 열어 확인합니다.

## 읽기 순서

- [x] 1. `UI,UX 레퍼런스 그냥 레퍼런스임!!/README.md`
  - 구분: 레퍼런스 프로젝트 설명
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/README.md`
- [x] 2. `UI,UX 레퍼런스 그냥 레퍼런스임!!/package.json`
  - 구분: 프론트엔드 의존성 및 실행 스크립트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/package.json`
- [x] 3. `UI,UX 레퍼런스 그냥 레퍼런스임!!/package-lock.json`
  - 구분: 의존성 잠금 파일
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/package-lock.json`
- [x] 4. `UI,UX 레퍼런스 그냥 레퍼런스임!!/metadata.json`
  - 구분: 프로젝트 메타데이터
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/metadata.json`
- [x] 5. `UI,UX 레퍼런스 그냥 레퍼런스임!!/index.html`
  - 구분: Vite HTML 진입점
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/index.html`
- [x] 6. `UI,UX 레퍼런스 그냥 레퍼런스임!!/vite.config.ts`
  - 구분: Vite 설정
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/vite.config.ts`
- [x] 7. `UI,UX 레퍼런스 그냥 레퍼런스임!!/tsconfig.json`
  - 구분: TypeScript 설정
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/tsconfig.json`
- [x] 8. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/types.ts`
  - 구분: 타입 정의
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/types.ts`
- [x] 9. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/data.ts`
  - 구분: UI 표시용 데이터
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/data.ts`
- [x] 10. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/main.tsx`
  - 구분: React 진입점
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/main.tsx`
- [x] 11. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/App.tsx`
  - 구분: React 앱 루트 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/App.tsx`
- [x] 12. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/index.css`
  - 구분: 전역 스타일
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/index.css`
- [x] 13. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/Header.tsx`
  - 구분: 헤더 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/Header.tsx`
- [x] 14. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/Sidebar.tsx`
  - 구분: 사이드바 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/Sidebar.tsx`
- [x] 15. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/HomeView.tsx`
  - 구분: 홈 화면 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/HomeView.tsx`
- [x] 16. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/DashboardView.tsx`
  - 구분: 대시보드 화면 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/DashboardView.tsx`
- [x] 17. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/InventoryView.tsx`
  - 구분: 저장매체/자산 화면 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/InventoryView.tsx`
- [x] 18. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/ApprovalView.tsx`
  - 구분: 승인 관리 화면 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/ApprovalView.tsx`
- [x] 19. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/LogsView.tsx`
  - 구분: 로그 점검 화면 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/LogsView.tsx`
- [x] 20. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/InspectionView.tsx`
  - 구분: 점검 화면 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/InspectionView.tsx`
- [x] 21. `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/ReportView.tsx`
  - 구분: 보고서 화면 컴포넌트
  - 현재 확인된 위치: `UI,UX 레퍼런스 그냥 레퍼런스임!!/src/components/ReportView.tsx`
