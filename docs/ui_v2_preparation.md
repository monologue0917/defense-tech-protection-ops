# UI v2 Preparation

## Purpose

Prepare lightweight UI tooling and design references for a future Streamlit UI redesign.

This step does not redesign pages yet. It only prepares the materials needed to improve the app visually while preserving the existing Python Streamlit architecture.

## Installed Runtime UI Packages

| Package | Version | Use | Install reason |
|---|---:|---|---|
| `streamlit-option-menu` | `0.4.0` | Sidebar/top navigation components | Replace the default Streamlit navigation feel with a more polished menu. |
| `streamlit-shadcn-ui` | `0.1.19` | Experimental cards/buttons/badges/tabs | Evaluate selected shadcn-style components inside Streamlit without converting to React. |

Note: `streamlit-shadcn-ui` installs `streamlit_extras` as a dependency. It is not added as a direct project dependency unless the code later imports it directly.

## Downloaded Design References

Downloaded from `VoltAgent/awesome-design-md`, surfaced by `getdesign.md`:

- IBM
- HashiCorp
- Meta
- Mastercard
- BMW
- Linear
- Sentry

These are reference documents only. They must not be treated as official brand guidelines.

## Recommended UI v2 Strategy

1. Keep Streamlit.
2. Add `.streamlit/config.toml` theme settings.
3. Rework `src/dtpoc/ui/styles.py`.
4. Rework `src/dtpoc/ui/components.py`.
5. Add Korean-first navigation labels.
6. Apply UI changes page by page.
7. Regenerate screenshots.
8. Run validation before merging into `main`.

## Guardrails

- Do not use logos or exact brand identity from downloaded references.
- Do not introduce React, Next.js, Node, Docker, Electron, or Tauri.
- Do not change CSV schemas.
- Do not change business logic as part of visual polish.
- Preserve Mock data notices.
- Keep the visual direction enterprise security operations and compliance focused.

## Current Branch Recommendation

Use branch:

`ui-v2-prep`

Keep `main` as the stable release candidate branch until the UI redesign is verified.

## Step 1 Foundation Status

Implemented on `ui-v2-prep`.

Scope completed:

- Added `.streamlit/config.toml` with a light enterprise dashboard theme.
- Reworked `src/dtpoc/ui/styles.py` into the UI v2 global design system.
- Reworked `src/dtpoc/ui/components.py` while preserving existing public helper names.
- Added small future-safe helpers for badges, table captions, evidence panels, report panels, and action notes.
- Did not change page layouts, CSV schemas, data loading, rule logic, or page names.

Validation completed:

- `python -m compileall src app.py pages`
- `pytest -q`
- `ruff check src tests scripts`
- `ruff format --check src tests scripts`
- `python scripts/check_all.py`
- `python scripts/streamlit_health_check.py`
- Streamlit AppTest render pass for Home and all 7 pages.
