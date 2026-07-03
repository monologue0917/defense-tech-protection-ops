# Tooling Decision Matrix

This repository remains a lightweight Python Streamlit portfolio for defense
technology protection / security operations workflows. The goal is a repeatable
local demo with Mock data, code quality gates, security quality gates,
dependency transparency, and Mock-data governance.

## Decision Categories

| Category | Meaning |
|---|---|
| A. Required runtime | Needed to run the Streamlit portfolio app. |
| B. Required development | Needed for tests, linting, and local quality gates. |
| C. Recommended lightweight quality tool | Useful now and light enough for a portfolio repository. |
| D. Real-world reference tool, do not install | Mentioned to show job-context awareness; represented conceptually only. |
| E. Optional future extension | Useful later after the portfolio stabilizes. |
| F. Explicitly excluded / do not install | Out of scope or likely to distract from the Streamlit portfolio. |

## Matrix

| Tool | Category | Install now? | Reason | Risk | Portfolio value | Command if installed | Why excluded/deferred if not installed |
|---|---|---:|---|---|---|---|---|
| streamlit | A | Yes | Runs the local dashboard. | Low; local web app only. | Core app runtime. | `pip install -r requirements.txt` | N/A |
| pandas | A | Yes | Loads and analyzes Mock CSV data. | Medium if schemas drift. | Supports inventory, approvals, logs, and reports. | `pip install -r requirements.txt` | N/A |
| duckdb | A | Yes | Enables local analytical queries without a server. | Low if kept modest. | Useful for future evidence queries and reporting. | `pip install -r requirements.txt` | N/A |
| plotly | A | Yes | Supports dashboard charts. | Low. | Makes operational status easier to read. | `pip install -r requirements.txt` | N/A |
| openpyxl | A | Yes | Supports Excel-compatible audit/report workflows. | Low. | Fits inspection tracking and report handoff. | `pip install -r requirements.txt` | N/A |
| PyYAML | A | Yes | Supports future YAML rule examples. | Low if used only locally. | Helps explain Sigma-style rule thinking later. | `pip install -r requirements.txt` | N/A |
| python-dateutil | A | Yes | Improves date parsing compatibility. | Low. | Helps monthly windows and due-date checks. | `pip install -r requirements.txt` | N/A |
| tabulate | A | Yes | Enables Markdown tables from pandas. | Low. | Supports readable report generation. | `pip install -r requirements.txt` | N/A |
| pydantic | A | Yes | Supports typed schema validation later. | Low if lightweight. | Strengthens data-quality story. | `pip install -r requirements.txt` | N/A |
| streamlit-option-menu | A | Yes | Provides a more polished Streamlit navigation component for UI v2. | Low; still Streamlit-native. | Helps reduce the default Streamlit sidebar feel. | `pip install -r requirements.txt` | N/A |
| streamlit-shadcn-ui | A | Yes | Provides experimental shadcn-style Streamlit components for UI v2 evaluation. | Medium; use selectively and keep fallback CSS/components. | Helps test more polished cards, buttons, badges, and tabs without React conversion. | `pip install -r requirements.txt` | N/A |
| ruff | B | Yes | Fast linting and formatting checks. | Low. | Shows code-quality discipline. | `python -m ruff check src tests scripts` | N/A |
| pytest | B | Yes | Verifies rules and data-loading behavior. | Low. | Proves detection logic is testable. | `python -m pytest -q` | N/A |
| pytest-cov | B | Yes | Enables coverage checks as tests grow. | Low. | Useful for final portfolio polish. | `pip install -r requirements-dev.txt` | N/A |
| pre-commit | C | Yes | Runs local quality hooks before commits. | Low; optional local workflow. | Makes the repository look more professional. | `pre-commit run --all-files` | N/A |
| bandit | C | Yes | Lightweight Python security scanner for `src` and `scripts`. | Medium false positives; should not block demos without review. | Shows secure-coding awareness. | `python scripts/security_scan.py` | N/A |
| pip-audit | C | Yes | Checks dependency advisories. | Medium; may require internet and a normal virtual environment. | Shows dependency-risk awareness. | `python scripts/security_scan.py` | N/A |
| detect-secrets | C | Yes | Scans source/config files for accidentally committed secrets. | Medium false positives if scanned against generated or reference folders. | Supports Mock-data and no-real-secret governance. | `python scripts/security_scan.py` | N/A |
| pip-licenses | C | Yes | Generates a dependency license inventory. | Low; report reflects current Python environment. | Adds dependency transparency for portfolio review. | `python scripts/generate_dependency_reports.py` | N/A |
| cyclonedx-bom | C | Yes | Generates a CycloneDX SBOM. | Medium; output depends on current environment and package metadata. | Shows supply-chain and dependency transparency. | `python scripts/generate_dependency_reports.py` | N/A |
| websocket-client | C | Yes | Allows `scripts/capture_screenshots.py` to use Chrome/Edge DevTools Protocol without Node/npm or Playwright. | Low; development-only screenshot automation. | Keeps UI v2 screenshots reproducible for portfolio review. | `python scripts/capture_screenshots.py` | N/A |
| mypy | E | No | Static typing would require broader annotations first. | Medium setup noise now. | Useful later after `src/dtpoc` matures. | N/A | Deferred to avoid fragile type gates before refactor stabilizes. |
| pyright | E | No | Similar value to mypy but adds another type-check path. | Medium setup noise now. | Optional future type check. | N/A | Deferred; ruff plus tests are enough now. |
| black | E | No | Ruff format can cover formatting without another formatter. | Medium because it may reformat many existing pages. | Formatting consistency later. | N/A | Deferred in favor of ruff format checks. |
| isort | E | No | Ruff already handles import ordering. | Low, but redundant. | Keeps toolchain simpler. | N/A | Deferred because ruff covers the need. |
| pandera | E | No | Strong DataFrame schema validation. | Medium extra schema layer and dependency weight. | Useful if CSV validation becomes richer. | N/A | Deferred; current schema validators and tests are enough. |
| frictionless | E | No | Good tabular data package validation. | Medium conceptual overhead. | Useful for formal data package governance later. | N/A | Deferred to avoid overbuilding Mock CSV governance. |
| mkdocs-material | E | No | Can publish polished documentation. | Medium dependency and content-maintenance overhead. | Useful for final GitHub Pages style docs. | N/A | Deferred until docs stabilize. |
| playwright | E | No | Can automate screenshots and UI smoke tests. | Medium browser install overhead. | Useful if CDP screenshot capture becomes insufficient. | N/A | Deferred because `websocket-client` plus local Chrome/Edge CDP is lighter for current screenshot needs. |
| semgrep | E | No | Powerful static security analysis. | Medium rule noise and setup cost. | Useful later for stronger code review signal. | N/A | Deferred; bandit is lighter and enough now. |
| streamlit-extras | A | Transitive | Installed only as an indirect dependency of `streamlit-shadcn-ui`. | Medium UI drift risk if imported broadly. | Available for UI v2 only if a component is clearly useful. | Installed through `streamlit-shadcn-ui` | Do not import directly unless later justified. |
| streamlit-aggrid | E | No | Interactive grid tables. | Medium extra frontend dependency and behavior changes. | Useful later for data-heavy tables. | N/A | Deferred because page behavior must not change yet. |
| GitHub Actions | E | No | CI can run checks automatically. | Low but requires repository workflow decisions. | Good final repository polish. | N/A | Deferred until local gates are stable. |
| Mermaid | E | No package | Markdown diagram syntax for docs. | Low if renderer supports it. | Useful for architecture/process diagrams. | N/A | Deferred as documentation syntax, not a Python dependency. |
| venv | C | Yes, via scripts | Standard Python environment isolation. | Low. | Best default for Windows reviewers. | `scripts\bootstrap_windows.bat` | N/A |
| portable Python | C | No repo dependency | Useful when Python is missing from PATH. | Medium; should not be committed. | Helps validation on restricted Windows PCs. | N/A | Documented fallback only. |
| uv | E | No | Fast Python package manager. | Medium unfamiliarity for reviewers. | Could speed setup later. | N/A | Deferred; plain pip is more universal. |
| pip-tools | E | No | Locking can improve reproducibility. | Medium maintenance overhead now. | Useful when exact dependency locking matters. | N/A | Deferred; simple requirements are enough now. |
| PowerShell scripts | C | Yes | Windows-friendly bootstrap and checks. | Low; execution policy needs docs. | Good for interview/demo setup. | `scripts\bootstrap_windows.ps1` | N/A |
| batch scripts | C | Yes | Friendly wrappers for cmd/double-click users. | Low. | Matches existing Windows workflow. | `scripts\*.bat` | N/A |
| Cyberdigm Destiny ECM | D | No | Commercial document centralization / ECM reference. | High legal/scope risk if replicated. | Helps explain document centralization, access control, sharing history, document use history, and export approval workflow. | N/A | Real-world reference only; represented conceptually, not installed or replicated. |
| DLP solution | D | No | Real DLP products require endpoint/network integration and real policy. | Very high scope and data risk. | Job-relevant reference for log review and export control. | N/A | Represented by `mock_dlp_logs.csv` and rule classifiers only. |
| DRM solution | D | No | Real DRM controls document encryption/permissions and cannot be reproduced safely. | Very high scope and misuse risk. | Job-relevant reference for document rights and decrypt approval checks. | N/A | Represented by `mock_drm_logs.csv` and approval checks only. |
| EDR/EPP solution | D | No | Real endpoint security agents are out of scope. | High operational overhead. | Relevant to laptop export readiness checks. | N/A | Represented by `edr_status` in Mock laptop export data. |
| MDM solution | D | No | Real device management requires enrolled devices. | High privacy/infra risk. | Relevant to device control and facility/security operations. | N/A | Conceptual note only. |
| NAC | D | No | Real network access control requires network infrastructure. | High infrastructure risk. | Useful context for network/device control. | N/A | Conceptual note only. |
| network exchange / 망연계 system | D | No | Real cross-network transfer systems are controlled infrastructure. | Very high scope and security risk. | Central to approved data movement between separated networks. | N/A | Represented by `SECURE_GATEWAY` channel only. |
| vulnerability diagnosis tools | D | No | Real scanning can become offensive or environment-specific. | High misuse/noise risk. | Public activity context. | N/A | Mentioned as adjacent context only. |
| Excel | D | No | Practical office tool, not app runtime. | Low. | Inventory, inspection, and report workflows. | N/A | Represented by CSV and `openpyxl` support. |
| PowerPoint | D | No | Presentation tool, not app runtime. | Low. | Interview/demo reporting. | N/A | Future demo deck outside app runtime. |
| Sigma-style YAML rules | E | No | Good detection-rule explanation format. | Low if examples only. | Strong future security-portfolio addition. | N/A | Deferred; current rules are Python functions. |
| OPA/Rego concept | E | No | Policy-as-code can be discussed without installing OPA. | Medium if it distracts from Streamlit. | Useful for approval/control rules later. | N/A | Conceptual examples only. |
| Great Expectations | F | No | Heavy validation framework. | Medium setup and documentation overhead. | Current validators are sufficient. | N/A | Excluded; `src/dtpoc/data/validators.py` is enough now. |
| Wazuh | F | No | Heavy SOC platform. | Very high setup burden. | Overkill for Mock-data portfolio. | N/A | Excluded; not needed to show workflow understanding. |
| Appsmith | F | No | Changes application platform. | High. | Not needed. | N/A | Excluded; Streamlit remains the app platform. |
| NocoDB | F | No | Adds database/admin complexity. | High. | Mock CSVs are enough. | N/A | Excluded. |
| Docker | F | No | Adds platform overhead and changes setup story. | High scope creep. | Not needed for local Streamlit portfolio. | N/A | Excluded; Windows scripts are used instead. |
| osquery | F | No | Real endpoint telemetry is out of scope. | High privacy/telemetry risk. | Not needed. | N/A | Excluded. |
| React | F | No | Would convert the app direction. | High scope creep. | Not needed. | N/A | Excluded; UI references are inspiration only. |
| Next.js | F | No | Would introduce Node/frontend deployment concerns. | High scope creep. | Not needed. | N/A | Excluded. |
| Node/npm | F | No | Not needed for Python Streamlit app. | High risk of accidental frontend migration. | Not relevant to current scope. | N/A | Excluded; reference `package.json` is ignored. |
| Electron | F | No | Desktop packaging is out of scope. | High. | Not needed. | N/A | Excluded. |
| Tauri | F | No | Desktop packaging is out of scope. | High. | Not needed. | N/A | Excluded. |
| production SIEM/XDR platforms | F | No | Production security infrastructure is outside scope. | Very high. | Portfolio demonstrates workflow understanding, not SOC deployment. | N/A | Excluded. |

## Install-Now Summary

New lightweight tools added in this pass:

```text
detect-secrets
pip-licenses
cyclonedx-bom
```

Already accepted lightweight tools:

```text
pre-commit
bandit
pip-audit
```

These are development-only tools in `requirements-dev.txt`. Runtime dependencies
remain clean and focused on the Streamlit app.

## Destiny ECM Policy

Public vendor case material indicates that LIG Defense & Aerospace adopted
Cyberdigm Destiny ECM. This project treats Destiny ECM only as a commercial
reference for document centralization and enterprise content management.

This repository must not install, clone, imitate, or claim internal knowledge of
Destiny ECM. The only permitted representation is conceptual:

- document centralization
- document access control
- sharing history
- document use history
- export approval workflow
- evidence management for audits

A possible future portfolio feature is a Mock document-control or evidence
matrix module, but it must remain generic and Mock-only.

## UI Reference Folder Note

The `UI,UX 레퍼런스 그냥 레퍼런스임!!` folder is reference material only. Its
`package-lock.json` is 0 bytes, and the folder also contains a `package.json`.
Because this repository remains a Streamlit project, no Node tooling is
introduced and the reference lockfile is ignored.
