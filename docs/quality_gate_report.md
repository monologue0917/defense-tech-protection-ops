# Quality Gate Report

Last updated: 2026-07-03

## Dependency Status

| Area | Status | Notes |
|---|---|---|
| Runtime dependencies | Passed | Installed and validated in a normal local Python 3.12.8 `.venv`. UI v2 prep added `streamlit-option-menu==0.4.0` and `streamlit-shadcn-ui==0.1.19`; `pillow` remains pinned to `12.2.0`. |
| Development dependencies | Passed | `ruff`, `pytest`, `pytest-cov`, `pre-commit`, `bandit`, `pip-audit`, `detect-secrets`, `pip-licenses`, `cyclonedx-bom`, and `websocket-client` are available in the local validation runtime. |
| Optional quality tools | Passed | `bandit`, `detect-secrets`, and `pip-audit` passed in the latest local `.venv` run. |

## Runtime Checks

| Check | Status | Evidence |
|---|---|---|
| compileall | Passed | `python -m compileall .` completed successfully. |
| project validator | Passed | `python scripts/validate_project.py` checked 10 folders, 53 required files, and 6 Mock CSV schemas. |
| smoke check | Passed | `python scripts/smoke_check.py` imported key modules, loaded Mock data, ran sample rules, and generated a report. |
| Streamlit health check | Passed | `python scripts/streamlit_health_check.py` detected port `8501` in use, started the app on `8502`, and received HTTP 200 at `http://127.0.0.1:8502`. |
| unified checker | Passed | `python scripts/check_all.py` passed all critical checks and optional checks passed or were skipped. |
| dependency reports | Passed | `python scripts/generate_dependency_reports.py` generated `docs/dependency_licenses.md` and `sbom/cyclonedx.json`; `docs/sbom.md` documents the SBOM purpose and regeneration flow. |
| UI screenshot capture | Passed | `python scripts/capture_screenshots.py` regenerated 8 UI v2 screenshots in `screenshots/` using local Chrome/Edge DevTools Protocol. |

## Lint And Test Checks

| Check | Status | Evidence |
|---|---|---|
| pytest | Passed | `pytest -q` passed 24 tests. |
| ruff | Passed | `ruff check src tests scripts` reported no issues. |
| ruff format | Passed | `ruff format --check src tests scripts` reported all checked files already formatted. |
| bandit scan | Passed | `python scripts/security_scan.py` reported no bandit findings. |
| detect-secrets scan | Passed | `python scripts/security_scan.py` reported no potential secrets in scoped source/config files. |
| pip-audit advisory scan | Passed | Latest run completed against the OSV vulnerability service and reported no advisories. |
| dependency license report | Passed | `docs/dependency_licenses.md` generated with `pip-licenses`. |
| CycloneDX SBOM | Passed | `sbom/cyclonedx.json` generated with `cyclonedx-bom`. |
| UI v2 AppTest render | Passed | Home plus all 7 Streamlit pages rendered with zero Streamlit exceptions. |

## Known Limitations

- `pip-audit` passed in the latest local `.venv` run. It remains advisory in `scripts/security_scan.py` because network or certificate issues can occur on restricted Windows PCs.
- `bandit` can produce false positives for local validation scripts, so it remains optional in the unified checker.
- `detect-secrets` is scoped to source/config files to avoid noisy generated folders and UI reference exports.
- Dependency reports reflect the current Python validation environment.
- Streamlit health checks confirm that the server responds. All 8 Streamlit pages passed AppTest rendering with zero page exceptions.
- The stable v1.0 RC release is already backed up on GitHub. The current `ui-v2-prep` branch prepares optional UI redesign tooling and references.
- Real-world tools such as Destiny ECM, DLP, DRM, EDR/EPP, MDM, NAC, and network exchange systems are documented as references only and are not installed.

## Next Recommended Step

Review UI v2 on the `ui-v2-prep` branch:

- keep `main` untouched until the user explicitly approves a merge,
- inspect regenerated screenshots in `screenshots/`,
- run `python scripts/check_all.py` and `python scripts/streamlit_health_check.py` before merge,
- merge only after visual review confirms the UI direction is acceptable.
