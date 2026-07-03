# UI/UX Implementation Plan

## UI/UX Goal

This project is a job-ready portfolio for defense technology protection and security operations. The UI should look like an enterprise security operations and compliance dashboard, while staying a local Python Streamlit app with Mock data only.

The goal of phase 4A is to build the shared design foundation and apply it first to the three most important interview pages:

- `pages/1_dashboard.py`
- `pages/4_log_review.py`
- `pages/3_export_approval.py`

## Stitch Reference Interpretation

The Stitch/UI reference files are used only as visual inspiration. The useful reference patterns are:

- KPI card grids for fast operational scanning.
- Light backgrounds with white content surfaces.
- Clear page hierarchy with title, subtitle, and section headers.
- Status and risk badges for audit/compliance review.
- Dense but readable tables for operations work.
- A serious admin-console feel instead of a marketing page.

## What To Apply

- Light gray app background.
- White cards with subtle borders.
- Navy/blue enterprise accents.
- Green, orange, and red tones for success, warning, and danger states.
- Shared page headers.
- Shared Mock data warning panels.
- Shared KPI cards.
- Shared section headings.
- Shared badge helpers for status and risk display.
- Footer notes that help the user explain the screen in an interview.

## What Not To Apply

- React, Next.js, Node, npm, or other frontend tooling.
- Cyberpunk, hacker terminal, neon green on black, or weapon imagery.
- Real company logos or fake internal LIG branding.
- Any wording that implies DLP/DRM bypass or real internal system access.
- Real company data, real defense data, or real security logs.
- Large page rewrites or CSV schema changes.

## Design Tokens

| Token | Value | Use |
|---|---:|---|
| background | `#F6F8FB` | Page background |
| surface | `#FFFFFF` | Cards and panels |
| navy | `#0B1F3A` | Sidebar/header emphasis |
| blue | `#2563EB` | Primary accent |
| green | `#16A34A` | Success/normal |
| orange | `#F59E0B` | Warning/review |
| red | `#DC2626` | Danger/risk |
| gray | `#64748B` | Muted text |
| border | `#E2E8F0` | Card and table borders |
| text | `#0F172A` | Main text |

## Component Strategy

Shared UI helpers live in `src/dtpoc/ui/`:

- `styles.py`: global CSS, design tokens, card/table/badge/panel styling.
- `components.py`: page header, Mock data notice, section title, KPI card/grid, status badge, risk badge, info panel, footer note, label formatter.

The helpers are intentionally simple and Streamlit-native. HTML rendering is limited to controlled component markup, and dynamic values are escaped before being inserted into HTML.

## Page-By-Page Polish Plan

### Dashboard

- Replace default title/warning with shared enterprise page header and Mock data notice.
- Replace default metrics with KPI cards.
- Keep existing data loading, chart, action-required, and department summary logic.
- Add a footer note for interview explanation.

### DLP/DRM Log Review

- Replace default title/warning with shared page header and Mock data notice.
- Add visible review/risk badges.
- Replace default metrics with KPI cards.
- Keep existing DLP/DRM classification logic and approval cross-check logic.
- Add a footer note for interview explanation.

### Export Approval

- Replace default title/warning with shared page header and Mock data notice.
- Replace default metrics with KPI cards.
- Keep existing approval logic, filters, tables, charts, policy notes, and mock approval form.
- Add a footer note for interview explanation.

## Accessibility And Readability

- Avoid tiny decorative text.
- Keep section titles compact and consistent.
- Use color plus text labels, not color alone.
- Preserve dense tables because the target user is scanning operational evidence.
- Avoid decorative backgrounds that reduce table readability.

## Mock Data And Branding Reminders

- All screens must keep Mock data warnings visible.
- Do not use real company logos or real internal branding.
- Do not introduce real DLP, DRM, EDR, MDM, NAC, ECM, or security-log integrations.
- Public real-world tools are represented only as concepts and interview talking points.

## Validation Plan

Run the canonical UI task checks:

- `python -m compileall .`
- `python scripts/validate_project.py`
- `python scripts/smoke_check.py`
- `pytest -q`
- `ruff check src tests scripts`
- `ruff format --check src tests scripts`
- `python scripts/security_scan.py`
- `python scripts/generate_dependency_reports.py`
- `python scripts/check_all.py`
- `python scripts/streamlit_health_check.py`
