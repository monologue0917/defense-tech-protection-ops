# Control Evidence Matrix

## Purpose

The Control Evidence Matrix connects defense technology protection control areas
to Mock evidence sources, related Streamlit pages, current status, risk level,
and action items.

This turns the portfolio from a set of operational screens into an
audit/evidence-ready security operations project.

## Scope

- This is a portfolio feature, not a production audit system.
- All rows use Mock or conceptual evidence only.
- No real company data, real defense data, real security logs, or real internal
  system names are used.
- Commercial tools are not installed, replicated, or connected.

## CSV

File: `data/mock_control_evidence_matrix.csv`

Required columns:

| Column | Meaning |
|---|---|
| `control_id` | Unique Mock control identifier |
| `control_area` | Control domain such as media, export, DLP, DRM, reporting |
| `control_item` | Inspection or control item |
| `control_objective` | Why the control exists |
| `evidence_source` | Human-readable evidence source |
| `related_page` | Related Streamlit page |
| `related_mock_data` | Mock CSV, report, script, or document source |
| `current_status` | `COVERED`, `REVIEW_REQUIRED`, `CONCEPT_COVERED`, `FUTURE_EXTENSION`, `NOT_APPLICABLE` |
| `risk_level` | `LOW`, `MEDIUM`, `HIGH`, `CRITICAL` |
| `action_needed` | Follow-up action for the portfolio evidence |
| `owner_role` | Generic owner role |
| `review_cycle` | Suggested review cadence |
| `real_world_reference` | Safe public or conceptual reference |
| `implementation_scope` | What is implemented and what is intentionally not implemented |
| `notes` | Additional Mock-only notes |

## Evidence Mapping

| Control area | Evidence representation |
|---|---|
| 저장매체 관리 | `mock_media_inventory.csv` |
| 자료반출 승인 | `mock_export_requests.csv` |
| 노트북/보안매체 반출 점검 | `mock_laptop_export.csv` |
| DLP 로그 점검 | `mock_dlp_logs.csv` |
| DRM 로그 점검 | `mock_drm_logs.csv` |
| 망연계/외부메일 반출 통제 | export approval records and DLP Mock logs |
| 문서중앙화/문서통제 | concept-only mapping across export approval and DLP/DRM Mock logs |
| 월별 보고/증빙관리 | monthly report page and report sample |
| 품질 게이트/보안 스캔 | validation scripts, security scan, dependency reports |
| 오픈소스 라이선스/SBOM | `docs/dependency_licenses.md` and `sbom/cyclonedx.json` |

## Destiny ECM Safe Wording

Destiny ECM is treated as a public real-world reference for document
centralization concepts only. This project does not install, replicate, or claim
internal knowledge of Destiny ECM.

Safe interview wording:

> Public material indicates document centralization is relevant. I represented it
> conceptually as a control layer for document access, sharing, export approval,
> document use history, and audit evidence using Mock data.

## Interview Explanation

This page shows how a security operator can connect:

- control area
- inspection item
- Mock evidence data
- related operational screen
- current status
- risk level
- action needed

It is useful in an interview because it explains the project as an
evidence-management workflow, not just a dashboard.
