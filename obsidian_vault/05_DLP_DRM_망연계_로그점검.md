# 05_DLP_DRM_망연계_로그점검

> 프로젝트: Defense-Tech Protection Ops Center  
> 문서 목적: DLP, DRM, 망연계, 로그점검 개념과 프로젝트 구현 기준 정리  
> 활용 목적: 면접 대비, 기능 설계, 탐지 규칙 정리, 월별 보고서 근거 문서화  
> 데이터 기준: 전부 가상 Mock 데이터  
> 주의: 실제 회사 로그, 실제 보안정책, 실제 내부 시스템 정보는 사용하지 않음

---

## 1. 한 줄 요약

**DLP, DRM, 망연계 로그점검은 자료가 외부로 나갈 때 승인된 절차를 거쳤는지 확인하고, 승인번호 없는 반출·복호화·전송 이벤트를 찾아 조치하는 보안운영 업무다.**

이 프로젝트에서는 실제 보안솔루션을 구현하지 않고, **가상 DLP/DRM/망연계 로그를 기준으로 승인번호와 조치상태를 대조하는 업무 흐름**을 구현한다.

---

## 2. 이 문서의 핵심 메시지

면접에서 전달해야 할 메시지는 다음이다.

> DLP와 DRM은 단순히 이벤트를 보는 도구가 아니라, 자료반출 승인 이력과 연결해서 봐야 의미가 있다고 이해했습니다.

> 그래서 프로젝트에서는 Mock 로그와 자료반출 승인대장을 연결해 승인번호 없는 외부전송, DRM 해제, 야간 대량 반출, USB 쓰기 이벤트를 확인필요 또는 위험으로 분류하도록 설계했습니다.

---

## 3. DLP 개념 정리

### 3.1 DLP란

DLP는 **Data Loss Prevention**, 즉 자료유출방지 체계다.

방산기술보호 업무 관점에서 DLP는 다음 행위를 점검하는 데 연결된다.

```text
외부메일 첨부
USB 쓰기
파일 외부전송
대량 파일 이동
출력
개인메일 전송
망연계 외 우회 전송
```

### 3.2 DLP 업무에서 봐야 할 핵심

DLP 로그를 볼 때 중요한 것은 이벤트 자체보다 **승인 이력과의 대조**다.

예시:

```text
이벤트: 외부메일 첨부 발생
확인할 것: 자료반출 신청이 있었는가?
확인할 것: 승인번호가 있는가?
확인할 것: 수신자가 업무상 필요한 대상인가?
확인할 것: 파일 보안등급이 높은가?
확인할 것: 사후점검이 완료되었는가?
```

### 3.3 프로젝트에서의 DLP 구현 범위

실제 DLP 제품을 구현하지 않는다.

구현하는 것은 다음이다.

```text
DLP Mock 로그 CSV 업로드
DLP 이벤트 목록 표시
승인번호 누락 탐지
개인메일 수신자 탐지
야간 대량 반출 탐지
USB 쓰기 이벤트 표시
위험도 분류
조치상태 관리
월별 보고서 반영
```

---

## 4. DRM 개념 정리

### 4.1 DRM이란

DRM은 **Digital Rights Management**, 문서 암호화와 권한관리 체계다.

방산기술보호 업무 관점에서 DRM은 다음을 통제한다.

```text
문서 열람 권한
문서 출력 권한
문서 복사 권한
암호화 해제 권한
권한 변경 이력
출력자료 워터마크
```

### 4.2 DRM 업무에서 봐야 할 핵심

DRM 로그에서 중요한 이벤트는 특히 **DRM 해제**다.

DRM 해제는 문서를 외부로 제출하거나 다른 시스템으로 반출하기 위해 필요할 수 있지만, 승인 없이 발생하면 위험하다.

점검 포인트:

```text
DRM 해제 사유가 있는가?
승인번호가 있는가?
승인자가 있는가?
해제된 파일의 보안등급은 무엇인가?
해제 후 외부전송이 발생했는가?
권한 변경 로그가 반복 발생했는가?
```

### 4.3 프로젝트에서의 DRM 구현 범위

실제 DRM을 구현하지 않는다.

구현하는 것은 다음이다.

```text
DRM Mock 로그 CSV 업로드
DRM 해제 이벤트 표시
승인번호 없는 DRM 해제 탐지
보안등급 높은 파일의 권한변경 탐지
출력권한 부여 후 반출 이벤트 확인
위험도 분류
조치상태 관리
월별 보고서 반영
```

---

## 5. 망연계 개념 정리

### 5.1 망연계란

망연계는 분리된 망 사이에서 자료를 이동할 때 승인된 절차와 시스템을 통해 전송하도록 관리하는 체계다.

방산기술보호 업무에서는 다음 개념과 연결된다.

```text
업무망
인터넷망
보안망
망분리
망간 자료교환시스템
전산자료 반출
우회 전송 경로 확인
```

### 5.2 망연계 업무에서 봐야 할 핵심

망연계는 단순 전송수단이 아니라 **자료반출 통제 지점**이다.

점검 포인트:

```text
망연계 반출 신청이 있었는가?
승인번호가 있는가?
파일명과 신청 파일명이 일치하는가?
보안등급이 높은 자료인가?
사후점검이 완료되었는가?
망연계를 거치지 않은 외부전송 이벤트가 있는가?
```

### 5.3 프로젝트에서의 망연계 구현 범위

실제 망연계 시스템을 구현하지 않는다.

구현하는 것은 다음이다.

```text
자료반출 수단에 SECURE_GATEWAY 값 부여
망연계 반출 신청/승인 이력 관리
망연계 로그 Mock 데이터 점검
사후점검 미완료 이벤트 표시
망연계가 아닌 외부메일/USB 반출 이벤트와 비교
```

---

## 6. 로그점검의 기본 원칙

### 6.1 로그는 단독으로 보면 부족하다

로그점검은 단순히 이벤트를 보는 것이 아니다.

다음 데이터가 연결되어야 한다.

```text
DLP 로그
DRM 로그
자료반출 승인대장
저장매체 관리대장
노트북 반출 점검대장
사용자/부서 기준정보
월별 조치현황
```

### 6.2 핵심 연결 키

프로젝트에서는 다음 값을 중심으로 데이터를 연결한다.

```text
approval_id
user_id
department_id
file_name
event_time
media_id
export_id
```

### 6.3 핵심 질문

로그점검 시 던져야 할 질문:

```text
이 이벤트는 승인된 업무인가?
승인번호가 있는가?
승인된 파일과 로그상 파일이 일치하는가?
승인된 수단과 실제 반출수단이 일치하는가?
보안등급이 높은 파일인가?
야간 또는 비정상 시간대 발생인가?
반복 발생 사용자인가?
조치상태가 기록되었는가?
```

---

## 7. 프로젝트 데이터 구조

### 7.1 DLP Mock 로그

파일명:

```text
mock_dlp_logs.csv
```

주요 컬럼:

```text
event_id
event_time
user_id
user_name
department_id
department_name
action
file_name
file_classification
channel
recipient
approval_id
dlp_detected
risk_level
status
rule_id
```

### 7.2 DRM Mock 로그

파일명:

```text
mock_drm_logs.csv
```

주요 컬럼:

```text
event_id
event_time
user_id
user_name
department_id
department_name
action
file_name
file_classification
approval_id
approval_status
risk_level
status
rule_id
```

### 7.3 자료반출 승인대장

파일명:

```text
mock_export_requests.csv
```

주요 컬럼:

```text
export_id
requester_id
requester_name
department_id
department_name
export_channel
recipient
file_name
file_classification
export_purpose
requested_at
approver_name
approval_status
approval_id
exported_at
post_review_status
```

---

## 8. DLP 탐지 규칙

### 8.1 DLP-R001: 승인번호 없는 외부전송

```text
조건:
channel IN (EXTERNAL_EMAIL, NETWORK_TRANSFER, SECURE_GATEWAY)
AND approval_id IS NULL

결과:
risk_level = HIGH
status = REVIEW_REQUIRED
```

면접 설명:

> 자료가 외부로 전송되었는데 승인번호가 없으면 승인 절차 누락 가능성이 있으므로 확인필요로 분류했습니다.

---

### 8.2 DLP-R002: 야간 시간대 대량 반출

```text
조건:
event_time BETWEEN 20:00 AND 06:00
AND action = BULK_EXPORT

결과:
risk_level = MEDIUM
status = REVIEW_REQUIRED
```

면접 설명:

> 야간 대량 반출은 정상 업무일 수도 있지만, 일반적인 업무시간 외 대량 이벤트이므로 추가 확인이 필요하다고 판단했습니다.

---

### 8.3 DLP-R003: USB 쓰기 이벤트

```text
조건:
action = USB_WRITE

결과:
risk_level = MEDIUM
status = REVIEW_REQUIRED
```

추가 확인:

```text
해당 사용자에게 발급된 저장매체가 있는가?
해당 저장매체가 회수예정일을 초과하지 않았는가?
자료반출 승인번호가 있는가?
```

면접 설명:

> USB 쓰기 이벤트는 저장매체 관리대장과 함께 봐야 하므로 별도 확인필요 이벤트로 분류했습니다.

---

### 8.4 DLP-R004: 개인메일 수신자 포함

```text
조건:
recipient contains gmail.com
OR recipient contains naver.com
OR recipient contains daum.net
OR recipient contains outlook.com

결과:
risk_level = HIGH
status = REVIEW_REQUIRED
```

면접 설명:

> 외부메일 반출에서 개인메일 도메인이 포함되면 업무상 승인 여부를 더 엄격히 확인해야 한다고 판단했습니다.

---

### 8.5 DLP-R005: 보안등급 높은 파일의 승인 누락

```text
조건:
file_classification IN (CONFIDENTIAL, RESTRICTED)
AND approval_id IS NULL

결과:
risk_level = HIGH
status = REVIEW_REQUIRED
```

면접 설명:

> 보안등급이 높은 파일은 승인번호와 승인자 이력이 반드시 필요하다고 보고 탐지 규칙에 반영했습니다.

---

## 9. DRM 탐지 규칙

### 9.1 DRM-R001: 승인번호 없는 DRM 해제

```text
조건:
action = DRM_DECRYPT
AND approval_id IS NULL

결과:
risk_level = HIGH
status = REVIEW_REQUIRED
```

면접 설명:

> DRM 해제는 문서 보호 상태를 변경하는 행위이기 때문에 승인번호가 없는 경우 확인필요로 분류했습니다.

---

### 9.2 DRM-R002: 대외비/제한자료 DRM 해제

```text
조건:
action = DRM_DECRYPT
AND file_classification IN (CONFIDENTIAL, RESTRICTED)

추가 조건:
approval_id IS NULL OR approval_status != APPROVED

결과:
risk_level = HIGH
status = REVIEW_REQUIRED
```

면접 설명:

> 보안등급이 높은 자료의 DRM 해제는 승인상태와 반드시 대조해야 한다고 판단했습니다.

---

### 9.3 DRM-R003: 권한 변경 반복 발생

```text
조건:
action = PERMISSION_CHANGE
AND same user count >= 3 within 24h

결과:
risk_level = MEDIUM
status = REVIEW_REQUIRED
```

면접 설명:

> 권한 변경이 반복되면 정상 업무일 수 있지만, 권한 오남용 가능성을 배제할 수 없어 확인필요로 분류했습니다.

---

### 9.4 DRM-R004: 출력권한 부여 후 반출 이벤트

```text
조건:
DRM action = PRINT_PERMISSION_GRANTED
AND DLP action IN (EMAIL_ATTACHMENT, USB_WRITE, NETWORK_TRANSFER)
AND same file_name within 24h

결과:
risk_level = MEDIUM
status = REVIEW_REQUIRED
```

면접 설명:

> 출력권한 부여와 외부전송 이벤트가 가까운 시간에 발생하면 업무상 승인 여부를 확인해야 한다고 판단했습니다.

---

## 10. 망연계/자료반출 탐지 규칙

### 10.1 NET-R001: 망연계 반출 후 사후점검 미완료

```text
조건:
export_channel = SECURE_GATEWAY
AND approval_status = EXPORTED
AND post_review_status != COMPLETED

결과:
risk_level = MEDIUM
status = REVIEW_REQUIRED
```

---

### 10.2 NET-R002: 외부메일 우회 전송 의심

```text
조건:
export_channel != SECURE_GATEWAY
AND file_classification IN (CONFIDENTIAL, RESTRICTED)
AND channel = EXTERNAL_EMAIL

결과:
risk_level = HIGH
status = REVIEW_REQUIRED
```

---

### 10.3 NET-R003: 승인된 수단과 실제 채널 불일치

```text
조건:
mock_export_requests.export_channel != mock_dlp_logs.channel
AND same approval_id

결과:
risk_level = MEDIUM
status = REVIEW_REQUIRED
```

---

## 11. Sigma Rule 반영 예시

### 11.1 승인번호 없는 DRM 해제

```yaml
title: DRM Decryption Without Approval ID
id: mock-drm-001
status: experimental
description: 승인번호 없이 DRM 해제가 발생한 Mock 이벤트 탐지
logsource:
  product: mock_drm
detection:
  selection:
    action: "DRM_DECRYPT"
    approval_id: ""
  condition: selection
fields:
  - event_time
  - user_name
  - department_name
  - file_name
  - file_classification
level: high
```

### 11.2 승인번호 없는 외부메일 첨부

```yaml
title: External Email Attachment Without Approval
id: mock-dlp-001
status: experimental
description: 승인번호 없는 외부메일 첨부 이벤트 탐지
logsource:
  product: mock_dlp
detection:
  selection:
    action: "EMAIL_ATTACHMENT"
    channel: "EXTERNAL_EMAIL"
    approval_id: ""
  condition: selection
fields:
  - event_time
  - user_name
  - department_name
  - recipient
  - file_name
level: high
```

### 11.3 야간 대량 반출

```yaml
title: After Hours Bulk Export
id: mock-dlp-002
status: experimental
description: 야간 시간대 대량 반출 Mock 이벤트 탐지
logsource:
  product: mock_dlp
detection:
  selection:
    action: "BULK_EXPORT"
  timeframe: "20:00-06:00"
  condition: selection
fields:
  - event_time
  - user_name
  - department_name
  - file_name
level: medium
```

---

## 12. OPA/Rego 정책 예시

### 12.1 자료반출 승인 정책

```rego
package export_policy

default allow = false

allow {
  input.approval_status == "APPROVED"
  input.approval_id != ""
  input.export_purpose != ""
}

review_required {
  input.file_classification == "CONFIDENTIAL"
  input.approval_id == ""
}

review_required {
  input.file_classification == "RESTRICTED"
  input.approval_id == ""
}

deny {
  input.export_channel == "EXTERNAL_EMAIL"
  contains(input.recipient, "gmail.com")
}
```

### 12.2 DRM 해제 정책

```rego
package drm_policy

default allow_decrypt = false

allow_decrypt {
  input.action == "DRM_DECRYPT"
  input.approval_status == "APPROVED"
  input.approval_id != ""
}

review_required {
  input.action == "DRM_DECRYPT"
  input.approval_id == ""
}
```

면접 설명:

> OPA/Rego는 실제 업무 규정을 대체하기 위한 것이 아니라, 자료반출 승인 조건을 코드화해 검토 기준을 명확히 표현해본 예시입니다.

---

## 13. 대시보드에서 보여줄 지표

### 13.1 DLP 지표

```text
전체 DLP 이벤트 수
승인번호 없는 외부전송 수
USB 쓰기 이벤트 수
개인메일 수신자 포함 이벤트 수
야간 대량 반출 수
조치 완료/대기 수
```

### 13.2 DRM 지표

```text
전체 DRM 이벤트 수
DRM 해제 이벤트 수
승인번호 없는 DRM 해제 수
권한 변경 이벤트 수
출력권한 부여 이벤트 수
조치 완료/대기 수
```

### 13.3 망연계 지표

```text
망연계 반출 신청 수
망연계 승인 완료 수
망연계 사후점검 미완료 수
승인 수단과 실제 전송채널 불일치 수
```

---

## 14. 월별 보고서에 포함할 내용

월별 보고서에는 다음을 포함한다.

```text
DLP 이벤트 총계
DRM 이벤트 총계
승인번호 누락 의심 건
개인메일 전송 의심 건
USB 쓰기 이벤트
야간 대량 반출
망연계 사후점검 미완료
부서별 이벤트 현황
조치 완료/대기 현황
개선 필요사항
```

보고서 문장 예시:

> 2026년 7월 DLP/DRM 로그 점검 결과, 승인번호 없는 외부전송 의심 2건, DRM 해제 승인번호 누락 의심 2건, 미회수 저장매체 사용자 반출 이벤트 1건이 확인되었다. 해당 건은 부서 담당자 확인 및 사후점검 대상으로 분류하였다.

---

## 15. 면접 예상 질문

### Q1. DLP와 DRM의 차이는 무엇인가요?

답변 방향:

```text
DLP는 자료가 외부로 유출되는 행위 자체를 탐지·차단·기록하는 체계다.
DRM은 문서 자체의 열람, 출력, 복호화, 권한을 통제하는 체계다.
DLP는 전송/반출 이벤트 중심이고, DRM은 문서 권한/암호화 상태 중심이다.
```

### Q2. 망연계는 왜 중요한가요?

답변 방향:

```text
분리된 망 사이에서 자료를 이동할 때 승인된 경로를 사용하도록 하기 때문이다.
방산기술자료가 외부망으로 임의 전송되지 않도록 통제하는 지점이다.
```

### Q3. 승인번호 없는 DRM 해제를 왜 위험으로 봤나요?

답변 방향:

```text
DRM 해제는 문서 보호상태가 변경되는 행위다.
승인번호가 없다면 정상 승인 절차를 거쳤는지 확인이 어렵다.
따라서 확인필요 또는 위험 이벤트로 분류했다.
```

### Q4. 실제 로그가 아닌 Mock 로그라 의미가 있나요?

답변 방향:

```text
실제 보안로그는 사용할 수 없기 때문에 Mock 데이터로 업무 흐름을 재현했다.
중요한 것은 실제 제품 연동이 아니라, 어떤 기준으로 로그를 보고 승인 이력과 대조하는지 이해하는 것이다.
```

### Q5. 이 프로젝트에서 가장 중요한 탐지 규칙은 무엇인가요?

답변 방향:

```text
자료반출 승인번호와 DLP/DRM 로그를 대조하는 규칙이다.
승인번호 없는 외부전송, DRM 해제, 야간 대량 반출, 개인메일 전송을 확인필요로 분류했다.
```

---

## 16. 구현 시 주의사항

```text
실제 DLP 우회 테스트 금지
실제 DRM 해제 기능 구현 금지
실제 방산자료 파일명 사용 금지
실제 회사 로그처럼 보이게 표현 금지
실제 임직원 정보 사용 금지
Mock 데이터라고 명확히 표시
공격형 보안이 아니라 통제·점검·증빙관리로 설명
```

---

## 17. 최종 정리

DLP, DRM, 망연계 로그점검의 핵심은 다음이다.

```text
승인 이력과 로그를 대조한다.
승인번호 없는 반출을 확인한다.
DRM 해제와 자료반출을 연결해서 본다.
USB 쓰기와 저장매체 대장을 연결해서 본다.
망연계/외부메일/보안USB 등 반출수단을 구분한다.
확인필요 이벤트를 조치상태와 월별 보고서로 남긴다.
```

프로젝트의 최종 메시지:

> 저는 DLP, DRM, 망연계 로그를 단순히 보는 것이 아니라, 자료반출 승인번호와 대조해 확인필요 이벤트를 찾고, 조치현황과 월별 보고서까지 이어지는 보안운영 흐름으로 이해했습니다.
