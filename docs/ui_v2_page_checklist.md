# UI v2 Page Checklist

## 공통 체크리스트

모든 페이지에 적용한다.

```text
[ ] Mock data notice 유지
[ ] 페이지 제목/부제목 v2 헤더 적용
[ ] KPI 카드 v2 적용
[ ] 섹션 제목 위계 통일
[ ] 필터 영역이 오류/위험처럼 보이지 않음
[ ] 표가 dense하지만 읽기 쉬움
[ ] 위험/상태 배지 색상 일관
[ ] 한국어 라벨 우선
[ ] 실제 회사/방산/보안 데이터처럼 오해될 표현 없음
[ ] 상용 보안도구 설치/연동처럼 보이는 표현 없음
[ ] 모바일/좁은 화면에서 텍스트 심각한 겹침 없음
[ ] AppTest 렌더링 예외 없음
```

## 1. Home / Project Overview

목표:

첫 3초 안에 프로젝트의 목적과 직무 적합성이 보여야 한다.

개선 항목:

```text
[ ] 상단 히어로를 문서형 카드에서 포트폴리오 overview로 개선
[ ] "Job-Ready Portfolio" 메시지 명확화
[ ] 핵심 업무 흐름 카드 구성
[ ] 저장매체 → 자료반출 → 로그점검 → 월별보고 → 증빙 매트릭스 흐름 시각화
[ ] Mock data 정책은 유지하되 덜 투박하게 표시
[ ] 면접 설명용 핵심 문장 배치
[ ] 스크린샷 첫 화면에서 주요 기능 카드 4개 이상 보이게 조정
```

주의:

- 랜딩페이지처럼 과장하지 않는다.
- 실제 내부 시스템처럼 보이게 하지 않는다.

## 2. Security Ops Dashboard

목표:

면접관이 가장 먼저 보는 보안운영 콘솔 느낌.

개선 항목:

```text
[ ] 데이터 로드 상태를 더 작고 보조적인 표로 정리
[ ] 월별 핵심 지표 KPI 카드 정돈
[ ] 확인 필요 항목을 issue queue 스타일로 개선
[ ] 차트 영역의 제목/간격 통일
[ ] 부서별 요약 표를 report-ready 느낌으로 개선
[ ] 상단에서 "현재 어떤 위험을 봐야 하는지" 즉시 보이게 함
```

주의:

- 숫자만 예쁘게 보이고 업무 맥락이 사라지면 안 된다.

## 3. Media Inventory Management

목표:

저장매체 발급/회수/미회수/분실 관리 화면처럼 보여야 한다.

개선 항목:

```text
[ ] KPI 카드의 상태 색상 재정의
[ ] 회수예정일 초과/분실 신고는 명확한 위험 신호로 표시
[ ] 필터 패널 compact화
[ ] 선택 chip 색이 빨간 오류처럼 보이지 않게 수정
[ ] 데이터 테이블 컬럼 가독성 개선
[ ] Mock 신규 등록 폼은 실제 처리보다 "시연용 Mock"으로 보이게 표시
```

주의:

- 저장매체 종류/부서/사용자 필터가 너무 복잡해 보이지 않게 한다.

## 4. Export Approval Management

목표:

자료반출 신청·승인·반출·사후점검 흐름이 보여야 한다.

개선 항목:

```text
[ ] 신청/검토/승인/반려/반출완료/사후점검 흐름을 stage 느낌으로 정리
[ ] 승인번호, 수신자, 반출수단, 보안등급의 중요도 강조
[ ] 확인 필요 자료반출을 별도 패널로 표시
[ ] 사후점검 대기 건이 묻히지 않게 표시
[ ] Mock 신청 폼 영역 디자인 정리
[ ] 승인정책 예시를 짧고 읽기 쉽게 정리
```

주의:

- 실제 승인 시스템처럼 오해되지 않게 Mock 맥락을 유지한다.

## 5. DLP/DRM Log Review

목표:

보안운영 직무 감각이 가장 강하게 드러나는 페이지.

개선 항목:

```text
[ ] REVIEW_REQUIRED/HIGH 배지 디자인 개선
[ ] DLP/DRM 로그 상세 탭 구조 정리
[ ] 승인번호 누락, 개인메일, USB 쓰기, DRM 해제를 issue cards로 표현
[ ] 조치완료/확인필요 상태 배지 정리
[ ] 승인대장 대조 영역을 evidence check 느낌으로 개선
[ ] 탐지 규칙 요약을 compact rule panel로 변경
```

주의:

- DLP/DRM 우회, 회피, 공격적 표현은 절대 넣지 않는다.
- 실제 로그처럼 보이되 Mock임을 명확히 한다.

## 6. Monthly Security Report

목표:

보고서 생성 기능이 감사/점검 업무와 연결돼 보여야 한다.

개선 항목:

```text
[ ] 보고 월 선택 영역을 report builder처럼 정리
[ ] 월별 종합 요약 KPI를 보고서 카드 느낌으로 개선
[ ] 확인 필요 탭의 표 디자인 통일
[ ] Markdown 미리보기를 보고서 프리뷰 패널로 개선
[ ] 다운로드 버튼을 명확한 주요 액션으로 배치
[ ] 보고 관점 설명을 너무 길지 않게 유지
```

주의:

- 보고서 페이지가 단순 텍스트 덩어리처럼 보이면 안 된다.

## 7. Laptop & Secure Media Export Check

목표:

노트북/보안매체 반출 전후 점검 흐름을 보여줘야 한다.

개선 항목:

```text
[ ] 반출 가능/추가검토/반출불가 KPI 색상 명확화
[ ] EDR 상태, DRM 해제 요청, 저장매체 이력, 복귀점검을 한 흐름으로 정리
[ ] 지표 해석 기준 expander 디자인 개선
[ ] 필터 패널 compact화
[ ] Mock 점검 입력 폼 정리
[ ] 복귀점검 필요 항목이 잘 보이게 함
```

주의:

- EDR/DRM이 실제 연동된 것처럼 표현하지 않는다.

## 8. Control Evidence Matrix

목표:

이 프로젝트의 차별화 포인트. 감사·실태조사 대응형 포트폴리오로 보이게 만든다.

개선 항목:

```text
[ ] 필터 영역을 audit filter panel로 정리
[ ] 증빙 매핑 KPI를 coverage board처럼 개선
[ ] 통제항목 테이블 가독성 개선
[ ] 상세 확인 영역을 evidence detail panel로 개선
[ ] real-world reference와 implementation scope를 명확히 구분
[ ] Destiny ECM은 개념 참조만 표시
[ ] mock_control_evidence_matrix.csv 기반임을 유지
```

주의:

- 실제 LIG 내부 통제항목 또는 실제 시스템 도입 현황처럼 보이면 안 된다.

## 스크린샷 체크리스트

UI v2 후 다시 생성한다.

```text
[ ] 01_home.png
[ ] 02_dashboard.png
[ ] 03_media_inventory.png
[ ] 04_export_approval.png
[ ] 05_log_review.png
[ ] 06_monthly_report.png
[ ] 07_laptop_export_check.png
[ ] 08_control_evidence_matrix.png
```

스크린샷 기준:

```text
[ ] 첫 화면에서 제목과 핵심 카드가 잘 보임
[ ] 좌측 메뉴가 한국어 중심으로 정돈됨
[ ] 필터가 과하게 빨갛거나 오류처럼 보이지 않음
[ ] Mock data notice가 보임
[ ] 텍스트가 겹치지 않음
[ ] 카드 높이가 과도하게 들쭉날쭉하지 않음
[ ] 표가 너무 작거나 답답하지 않음
[ ] 위험/상태 색상이 의미 있게 보임
```

## 최종 검증 체크리스트

```text
[ ] python scripts/check_all.py
[ ] python scripts/streamlit_health_check.py
[ ] 8개 페이지 AppTest 렌더링
[ ] 스크린샷 8장 재생성
[ ] git diff 직접 검토
[ ] main 병합 전 사용자 확인
```
