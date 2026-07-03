# Real-World Tool Mapping

This document maps real-world security and office tools to the portfolio scope.
It is intentionally conservative: commercial systems and real security tools are
not installed, replicated, or connected. They are represented only through Mock
data, generic workflow concepts, and interview talking points.

| Real-world tool/category | Confirmed or public evidence level | Role in actual security operations | Installed in this portfolio? | How represented in this portfolio | Related page | Related mock data | Interview talking point |
|---|---|---|---:|---|---|---|---|
| Cyberdigm Destiny ECM | Public vendor customer case; not direct internal configuration | Document centralization, access control, sharing history, document use history, export approval workflow | No | Conceptual document centralization and document-control/evidence-management idea only | Export Approval, DLP/DRM Log Review, Monthly Report, Control Evidence Matrix | `mock_export_requests.csv`, `mock_dlp_logs.csv`, `mock_drm_logs.csv`, `mock_control_evidence_matrix.csv` | I understand document centralization as a control layer for document access, sharing, use history, export approval, and audit evidence. |
| DLP | Public information security activity context; no product configuration | Detects and records external transfer, USB write, email attachment, bulk export, and potential data leakage | No | Mock DLP logs and Python rule classifiers | DLP/DRM Log Review, Dashboard, Monthly Report | `mock_dlp_logs.csv` | I review DLP events by comparing them with approval IDs, channels, recipients, and file classifications. |
| DRM | Defense technology protection self-check context and document-security concept | Controls document access, print, permission changes, and decrypt/release actions | No | Mock DRM logs and approval-number checks | DLP/DRM Log Review, Export Approval, Monthly Report | `mock_drm_logs.csv`, `mock_export_requests.csv` | I treat DRM decrypt as a document-protection state change that must be tied to approval evidence. |
| EDR/EPP | LIG D&A public information security activity context | Endpoint protection, malware prevention, endpoint detection, and response status | No | Mock laptop export check field for endpoint security state | Laptop & Secure Media Export Check | `mock_laptop_export.csv` | I connect laptop export approval with endpoint security status before and after export. |
| MDM | LIG D&A public information security activity context | Mobile/device management, facility/device control, and policy enforcement | No | Conceptual note only; possible future Mock device/visitor control module | Obsidian notes, future extension | None currently | I understand MDM as device-governance context, but I kept the app focused on core export/media/log workflows. |
| NAC | General network security control category | Controls whether devices can access internal networks | No | Conceptual reference only | Future extension | None currently | NAC is relevant to device/network control, but installing it would be infrastructure work outside this portfolio. |
| 망연계 / network exchange | LIG D&A public information security activity context and defense technology protection control concept | Approved data transfer between separated networks | No | `SECURE_GATEWAY` export channel and mock post-review checks | Export Approval, DLP/DRM Log Review, Monthly Report | `mock_export_requests.csv`, `mock_dlp_logs.csv` | I model network exchange as an approved transfer channel that still needs approval ID and post-review evidence. |
| Vulnerability diagnosis tools | LIG D&A public information security activity context | Finds and tracks vulnerabilities in external-facing systems | No | Documented as adjacent security-operations context only | Obsidian notes, future extension | None currently | I know vulnerability management is relevant, but this portfolio focuses on data-export control and evidence workflows. |
| Excel | Practical office/security operations tool | Inventory management, inspection tracking, report handoff, and ad hoc review | No separate install | CSV/Excel-compatible data and `openpyxl` support | Media Inventory, Export Approval, Monthly Report | All `data/*.csv` | I designed the data so it can be inspected and handed off in spreadsheet-friendly form. |
| PowerPoint | Practical interview/reporting tool | Summarizes audit findings, dashboard screenshots, and executive review material | No separate install | Future demo deck or screenshot package outside the app | Future screenshots/demo package | None currently | I can explain the workflow in a concise deck using screenshots, but the source of truth remains the Streamlit app and Mock data. |

## Scope Rules

- Do not install Destiny ECM, DLP, DRM, EDR/EPP, MDM, NAC, network exchange, SIEM, or XDR systems.
- Do not claim that this repository reproduces a real commercial product.
- Do not use real company data, real security logs, real defense data, or real internal configuration.
- Represent real-world tools through generic workflow concepts, Mock data, and clear disclaimers.

## Current Mock Module

The `Control Evidence Matrix` page now references these concepts generically:

- centralized document/evidence register
- approval ID linkage
- document use history
- sharing/export history
- post-review status
- monthly audit evidence summary

That future module must remain Mock-only and must not imitate commercial UI,
internal system names, or real vendor configuration.
