# DESIGN.md

## Project Visual Direction

Defense-Tech Protection Ops should look like a polished enterprise security operations and compliance dashboard, not a marketing landing page and not a hacking tool.

The visual target is:

- IBM Carbon-like enterprise structure
- HashiCorp-like operational clarity and restrained density
- Meta-like clean white surfaces and confident blue actions
- Linear-like precision in spacing and hierarchy
- Sentry-like observability cues for logs and risk states
- Small Mastercard-inspired warmth only for report/evidence panels
- Tiny BMW-inspired precision only for typography, lines, and spacing

Do not copy brand identity, logos, product names, imagery, or exact visual assets from any reference.

## Mood

- Professional
- Audit-ready
- Calm under pressure
- Dense but readable
- Trustworthy
- Security-operations focused

Avoid:

- Cyberpunk
- Neon terminal styling
- Hacker console visuals
- Weapon imagery
- Real company branding
- Fake internal system branding
- Consumer retail or automotive marketing composition

## Color Direction

Use a light enterprise dashboard base:

- App background: cool gray
- Primary surface: white
- Secondary surface: very light blue-gray
- Primary accent: enterprise blue
- Deep accent: navy
- Success: green
- Warning: amber/orange
- Danger: red
- Neutral text: near-black navy
- Muted text: blue-gray

Use warm Mastercard-like tones only as small supporting accents for report panels or evidence notes. Do not let cream/beige dominate the app.

Use BMW-like dark surfaces only sparingly for sidebar and high-contrast framing. Do not turn the app into a full dark theme.

## Typography

- Prefer clean system sans-serif.
- Use compact enterprise dashboard hierarchy.
- Avoid oversized landing-page hero typography inside operational pages.
- Use strong page titles, but keep section titles practical and scannable.
- Keep Korean labels readable and uncluttered.

## Layout

- Keep Streamlit multipage structure.
- Keep content constrained with generous but not wasteful spacing.
- Use dashboard cards for KPIs and repeated items.
- Avoid card-in-card nesting.
- Keep data tables dense and scannable.
- Put filters in compact control panels.
- Preserve Mock data notices on every page.

## Components

Required UI components for the next redesign:

- Page header with title, subtitle, and compact status chips
- Mock data notice banner
- KPI cards with colored left border or top accent
- Status badges
- Risk badges
- Filter panel
- Data table section header
- Evidence/report preview panel
- Sidebar navigation with Korean-first labels

## Page Priorities

1. Home: make the project message instantly understandable.
2. Dashboard: create the strongest first impression.
3. Control Evidence Matrix: make the audit/evidence mapping feel distinctive.
4. Log Review: make DLP/DRM review feel like a security operations workflow.
5. Export Approval: make approval status and post-review flow obvious.
6. Media Inventory and Laptop Export: keep dense but clean.
7. Monthly Report: make report generation feel audit-ready.

## Implementation Guardrails

- Keep the project as Python Streamlit.
- Do not introduce React, Next.js, Node, Docker, Electron, or Tauri.
- Do not change CSV schemas for UI purposes.
- Do not change business logic during visual polish unless needed to fix a bug.
- Do not use real company logos or real company data.
- Do not claim real Destiny ECM, DLP, DRM, EDR, MDM, NAC, or SIEM integration.
- Use downloaded getdesign.md files as reference only.

## Reference Files

Downloaded reference DESIGN.md files are stored under:

`docs/design_references/getdesign/`

Recommended weighting:

- IBM: 30%
- HashiCorp: 20%
- Meta: 20%
- Linear: 10%
- Sentry: 10%
- Mastercard: 5%
- BMW: 5%
