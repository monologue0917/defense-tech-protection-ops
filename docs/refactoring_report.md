# Refactoring Report

## Scope

This pass connects the existing Streamlit pages to the shared `src/dtpoc`
package without redesigning the UI, renaming pages, changing Mock CSV schemas,
or adding new features.

## Connected Shared Modules

| Area | Shared module | Applied to |
|---|---|---|
| App configuration and paths | `dtpoc.config` | `app.py`, all existing pages for `APP_TITLE` |
| CSV loading | `dtpoc.data.loader` | `app.py`, dashboard, media inventory, export approval, log review, monthly report, laptop export check |
| Defensive metrics | `dtpoc.domain.metrics` | `app.py`, dashboard, monthly report |
| Display labels | `dtpoc.domain.labels` | media inventory, export approval, log review, laptop export check |
| Rule classification | `dtpoc.domain.rules` | media inventory, export approval, log review, monthly report, laptop export check |

## Duplicate Logic Reduced

- Removed page-local CSV readers where a shared loader was safe to use.
- Removed duplicated count helpers from the dashboard and monthly report.
- Removed duplicated personal-mail and approval-rule logic from export, DLP,
  DRM, and laptop/export-check pages.
- Connected monthly report review classification to the same media, export,
  DLP, and DRM rule functions used by the operational pages.
- Centralized Korean display labels for status, risk, channels, device types,
  and rule results.

## Preserved Intentionally

- Existing Streamlit page layout and visual design.
- Existing page names and multipage structure.
- Existing Mock CSV schemas and data files.
- Existing detailed monthly report page composition.
- Existing page-specific header, caption, and Mock warning text.

The monthly report page still owns the long Korean Markdown report template
because moving that whole document builder now would risk changing user-facing
report output. The shared report builder remains available for smoke tests and
future report consolidation.

The minimal UI helpers in `src/dtpoc/ui/components.py` remain available, but
page headers were not replaced in this pass. Each page currently has slightly
different Korean explanatory text and Mock-data warnings, so replacing them now
would risk changing user-facing copy while this task is intended to be a safe
logic refactor rather than UI polish.

TODO: In the later UI/UX polish step, migrate page headers and Mock-data notices
to shared UI helpers after the final Korean copy is chosen.

## Installation Update

`pyproject.toml` now includes explicit `src` package discovery, and
`scripts/bootstrap_windows.ps1` installs the repository with `pip install -e .`.
This makes `dtpoc` imports stable for scripts, tests, and local Streamlit runs.

## Validation Target

The validation commands for this refactor are:

```powershell
python -m compileall .
python scripts/validate_project.py
python scripts/smoke_check.py
pytest -q
ruff check src tests scripts
ruff format --check src tests scripts
python scripts/security_scan.py
python scripts/generate_dependency_reports.py
python scripts/check_all.py
python scripts/streamlit_health_check.py
```

## Validation Results

Last verified: 2026-07-03

| Check | Result |
|---|---|
| `python -m compileall app.py pages src tests scripts` | Passed |
| `python scripts/validate_project.py` | Passed, checked 10 folders, 48 files, and 5 Mock CSV schemas |
| `python scripts/smoke_check.py` | Passed |
| `pytest -q` | Passed, 16 tests |
| `ruff check src tests scripts` | Passed |
| `ruff format --check src tests scripts` | Passed |
| `python scripts/security_scan.py` | Passed blocking checks; `pip-audit` remained advisory-skipped because the embedded validation runtime lacks `venv` |
| `python scripts/generate_dependency_reports.py` | Passed, regenerated dependency licenses and CycloneDX SBOM |
| `python scripts/check_all.py` | Passed |
| `python scripts/streamlit_health_check.py` | Passed, HTTP 200 on `http://127.0.0.1:8501` |

## Follow-up Feature

The Control Evidence Matrix feature was added after this refactor to map defense
technology protection control areas to Mock evidence sources, related pages,
current status, risk level, and action items.
