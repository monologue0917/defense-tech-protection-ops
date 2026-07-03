# Final Delivery Checklist

> Purpose: Long-running execution checklist for finishing `defense-tech-protection-ops` as a Job-Ready Portfolio v1.0.
>
> How to use: Every future Codex run should read `AGENTS.md`, `project_roadmap_target_state.md`, and this file before editing. After each completed task, update the relevant checkbox, add validation evidence, and keep the next action clear.

## 0. Non-Negotiable Project Rules

- [x] Confirm `AGENTS.md` was read before major work.
- [x] Confirm `project_roadmap_target_state.md` was read before major work.
- [x] Confirm this checklist was read before major work.
- [x] Keep the project as a Python Streamlit app.
- [x] Keep all data as Mock data only.
- [x] Do not use real company data.
- [x] Do not use real defense data.
- [x] Do not use real security logs.
- [x] Do not use real company logos or fake internal LIG branding.
- [x] Do not install or replicate Destiny ECM.
- [x] Represent Destiny ECM only as a public-reference document centralization concept.
- [x] Do not install real DLP, DRM, EDR, EPP, MDM, NAC, SIEM, XDR, or network exchange systems.
- [x] Do not add React, Next.js, Node, npm, Electron, Tauri, or Docker.
- [x] Do not change CSV schemas unless the user explicitly approves.
- [x] Do not remove Mock data warnings.
- [x] Do not add offensive security, bypass, exploit, malware, credential, or evasion features.

## 0.1 Tool And Installation Policy

The user preference is: do not let missing useful tools become a bottleneck. If a lightweight, safe, open-source tool is genuinely needed to complete the final portfolio, install or add it after a short decision check.

This does not override the hard bans above. It means "install what is necessary" inside the Python/Streamlit/Mock-data portfolio boundary.

Allowed when justified:

- [x] Lightweight Python runtime dependencies that directly support existing app behavior.
- [x] Lightweight Python development tools that improve testing, linting, security checks, screenshots, docs, packaging, or release quality.
- [x] Python-based screenshot or browser automation tools if needed for final screenshots.
- [ ] Python-based PDF/report/document generation tools if needed for interview packaging.
- [ ] Python-based image/document/spreadsheet helpers if needed for portfolio artifacts.
- [x] Windows-friendly helper scripts if they reduce setup or validation friction.

Decision rule before adding any tool:

- [x] Identify the bottleneck or deliverable it unlocks.
- [x] Prefer tools already installed in the project environment.
- [x] Prefer Python-native tools over platform-heavy tools.
- [x] Prefer dev-only dependencies in `requirements-dev.txt` when the tool is not needed at app runtime.
- [x] Add runtime dependencies to `requirements.txt` only when the Streamlit app itself needs them.
- [x] Document the decision in the relevant docs or checklist evidence.
- [x] Run validation after adding or using the tool.

Still forbidden unless the user gives a new explicit strategic approval:

- [x] Node/npm packages.
- [x] React, Next.js, Electron, Tauri, or Docker conversion.
- [x] Destiny ECM installation or replication.
- [x] Real DLP/DRM/EDR/EPP/MDM/NAC/SIEM/XDR/network exchange systems.
- [x] Wazuh, Appsmith, NocoDB, osquery, Great Expectations, or production SOC platforms.
- [x] Offensive security, exploit, bypass, malware, credential, or evasion tooling.
- [x] Real company, real defense, or real security-log data sources.

Environment note:

- [x] If a needed install requires network access or sandbox escalation, request approval with a clear reason.
- [x] If install is unavailable, document the blocker and use the safest local alternative.
- [x] Do not silently skip a tool if it is required for a final deliverable.

## 1. Current Known State

Use this section as a starting point, not as a substitute for discovery.

- [x] 1st architecture cleanup exists.
- [x] `src/dtpoc` package exists.
- [x] `tests/` exists.
- [x] `scripts/` exists.
- [x] Tooling and quality gate docs exist.
- [x] Control Evidence Matrix feature exists.
- [x] `data/mock_control_evidence_matrix.csv` exists.
- [x] `pages/7_control_evidence_matrix.py` exists.
- [x] UI/UX 4A target documents exist.
- [x] `docs/uiux_implementation_plan.md` exists.
- [x] `docs/uiux_polish_report.md` exists.
- [x] 4A shared UI helpers exist in `src/dtpoc/ui/components.py`.
- [x] 4A shared CSS exists in `src/dtpoc/ui/styles.py`.
- [x] 4A page polish has been applied to `pages/1_dashboard.py`.
- [x] 4A page polish has been applied to `pages/4_log_review.py`.
- [x] 4A page polish has been applied to `pages/3_export_approval.py`.
- [x] Re-verify current state before starting 4B.

Last known next task:

```text
Final QA completed. Remaining future work is optional PDF packaging or GitHub upload by the user.
```

## 2. Final Target State

The final project should prove:

- [x] Understanding of secure media inventory management.
- [x] Understanding of export approval workflows.
- [x] Understanding of laptop and secure media export checks.
- [x] Understanding of DLP/DRM Mock log review.
- [x] Understanding of document centralization and document control concepts.
- [x] Understanding of monthly reporting and evidence management.
- [x] Ability to connect controls, evidence, pages, risks, and actions.
- [x] Ability to explain the portfolio in 2 to 3 minutes.
- [x] Ability to show code quality through tests, linting, security scan, SBOM, and license reports.

Final identity:

```text
Defense Technology Protection
Security Operations
Evidence Management
Mock Data Governance
Audit-Ready Portfolio
```

## 3. Page Completion Checklist

### 3.1 Home / Project Overview, `app.py`

Goal: Make the home page a clear interview starting point.

- [x] Uses shared `inject_global_css()`.
- [x] Uses shared page header.
- [x] Shows visible Mock Data Only notice.
- [x] Explains project purpose in one clear paragraph.
- [x] Shows local execution / portfolio-system status.
- [x] Shows major feature cards.
- [x] Shows interview demo flow.
- [x] Shows quality gate summary.
- [x] Avoids real logos and internal-system wording.
- [x] Loads without Streamlit errors.

### 3.2 Security Ops Dashboard, `pages/1_dashboard.py`

Goal: First impression should read as an enterprise security operations dashboard.

- [x] Uses shared `inject_global_css()`.
- [x] Uses shared page header.
- [x] Shows visible Mock data warning.
- [x] Uses shared KPI cards.
- [x] Re-check table readability after 4B.
- [x] Re-check no business logic changed.
- [x] Loads without Streamlit errors.

### 3.3 Media Inventory Management, `pages/2_media_inventory.py`

Goal: Make the page feel like a secure media ledger / inventory control screen.

- [x] Uses shared `inject_global_css()`.
- [x] Uses shared page header.
- [x] Shows visible Mock data warning.
- [x] Uses KPI cards for total, issued, overdue, lost, returned/disposed if available.
- [x] Keeps existing data loading and CSV schema.
- [x] Keeps existing filters.
- [x] Keeps CSV download.
- [x] Adds clear section titles.
- [x] Uses status/risk badges where practical.
- [x] Loads without Streamlit errors.

### 3.4 Export Approval Management, `pages/3_export_approval.py`

Goal: Make the page feel like an approval workflow console.

- [x] Uses shared `inject_global_css()`.
- [x] Uses shared page header.
- [x] Shows visible Mock data warning.
- [x] Uses shared KPI cards.
- [x] Re-check filter, table, chart, policy-note readability after 4B.
- [x] Re-check no business logic changed.
- [x] Loads without Streamlit errors.

### 3.5 DLP/DRM Log Review, `pages/4_log_review.py`

Goal: Make the page feel like a professional Mock log review console, not a hacker tool.

- [x] Uses shared `inject_global_css()`.
- [x] Uses shared page header.
- [x] Shows visible Mock data warning.
- [x] Uses shared KPI cards.
- [x] Shows status/risk badge examples.
- [x] Re-check DLP/DRM tabs and approval cross-check readability after 4B.
- [x] Re-check no business logic changed.
- [x] Loads without Streamlit errors.

### 3.6 Monthly Security Report, `pages/5_monthly_report.py`

Goal: Make the page feel like an audit-ready monthly inspection report builder.

- [x] Uses shared `inject_global_css()`.
- [x] Uses shared page header.
- [x] Shows visible Mock data warning.
- [x] Uses KPI cards for report summary.
- [x] Keeps report generation behavior.
- [x] Keeps Markdown download.
- [x] Shows preview in a clear report panel.
- [x] Keeps report builder in `src/dtpoc/reports`.
- [x] Loads without Streamlit errors.

### 3.7 Laptop & Secure Media Export Check, `pages/6_laptop_export_check.py`

Goal: Make the page feel like a checklist / export security inspection workflow.

- [x] Uses shared `inject_global_css()`.
- [x] Uses shared page header.
- [x] Shows visible Mock data warning.
- [x] Uses KPI cards for total checks, review required, denied, post-check pending, overdue if available.
- [x] Keeps existing data loading and CSV schema.
- [x] Keeps existing filters.
- [x] Uses status/risk badges where practical.
- [x] Emphasizes pre-export and post-return check flow.
- [x] Loads without Streamlit errors.

### 3.8 Control Evidence Matrix, `pages/7_control_evidence_matrix.py`

Goal: Make the page feel like an audit / inspection evidence matrix.

- [x] Uses shared `inject_global_css()`.
- [x] Uses shared page header.
- [x] Shows visible Mock data warning.
- [x] Uses KPI cards for controls, review required, risk level, implementation coverage if available.
- [x] Keeps Destiny ECM as concept-only public reference.
- [x] Keeps existing data loading and CSV schema.
- [x] Shows control area, item, evidence source, related page, status, risk, action.
- [x] Uses status/risk badges where practical.
- [x] Loads without Streamlit errors.

## 4. 4B Remaining UI/UX Polish

Target files:

- [x] `app.py`
- [x] `pages/2_media_inventory.py`
- [x] `pages/5_monthly_report.py`
- [x] `pages/6_laptop_export_check.py`
- [x] `pages/7_control_evidence_matrix.py`
- [x] Optional: update `docs/uiux_polish_report.md` with 4B results.

4B rules:

- [x] Do not change CSV schemas.
- [x] Do not add dependencies.
- [x] Do not rename pages.
- [x] Do not remove downloads.
- [x] Do not remove Mock warnings.
- [x] Do not change core business logic.
- [x] Use existing shared UI helpers first.
- [x] Add small helper functions only if they reduce repeated UI code.
- [x] Keep Streamlit multipage behavior intact.

4B validation:

- [x] `python -m compileall .`
- [x] `python scripts/validate_project.py`
- [x] `python scripts/smoke_check.py`
- [x] `pytest -q`
- [x] `ruff check src tests scripts`
- [x] `ruff format --check src tests scripts`
- [x] `python scripts/security_scan.py`
- [x] `python scripts/generate_dependency_reports.py`
- [x] `python scripts/check_all.py`
- [x] `python scripts/streamlit_health_check.py`
- [x] Target page load sanity check for all 8 pages.

## 5. Interview Packaging

### 5.1 README Finalization

README must include:

- [x] One-line project introduction.
- [x] Job relevance.
- [x] Major features.
- [x] Page-by-page explanation.
- [x] Mock data policy.
- [x] How to run.
- [x] How to run quality gates.
- [x] How to run tests.
- [x] Screenshot section.
- [x] 2-minute demo flow.
- [x] Explicitly excluded items.
- [x] Future extension notes.

Recommended first sentence:

```text
Defense-Tech Protection Ops Center는 방산기술보호 직무의 저장매체 관리, 자료반출 승인, DLP/DRM Mock 로그 점검, 월별 보고, 통제·증빙 매트릭스를 가상 데이터 기반으로 구현한 로컬 실행형 보안운영 포트폴리오입니다.
```

### 5.2 Screenshots

Required screenshots:

- [x] `screenshots/01_home.png`
- [x] `screenshots/02_dashboard.png`
- [x] `screenshots/03_media_inventory.png`
- [x] `screenshots/04_export_approval.png`
- [x] `screenshots/05_log_review.png`
- [x] `screenshots/06_monthly_report.png`
- [x] `screenshots/07_laptop_export_check.png`
- [x] `screenshots/08_control_evidence_matrix.png`

Optional screenshots:

- [ ] `screenshots/09_quality_gate.png`
- [ ] `screenshots/10_report_download.png`

Screenshot rules:

- [x] No real company data.
- [x] No real defense data.
- [x] No real security logs.
- [x] Mock data warning visible where possible.
- [x] UI looks like enterprise security operations, not hacker/cyberpunk.

### 5.3 Demo Script

- [x] Update `docs/demo_script.md`.
- [x] Include 2 to 3 minute flow.
- [x] Include exact opening sentence.
- [x] Include page-by-page talking points.
- [x] Include the Mock data disclaimer.
- [x] Include Destiny ECM concept-only explanation.
- [x] Include quality gate explanation.

Recommended demo order:

```text
1. Home
2. Dashboard
3. Export Approval
4. DLP/DRM Log Review
5. Control Evidence Matrix
6. Monthly Report
```

Optional quick mentions:

- [ ] Media Inventory.
- [ ] Laptop Export Check.
- [ ] Quality Gate / SBOM / License Report.

### 5.4 Optional PDF Portfolio

Create only if time allows.

- [ ] Project overview.
- [ ] Job relevance.
- [ ] System structure.
- [ ] Key screens.
- [ ] Mock data design.
- [ ] DLP/DRM Mock review rules.
- [ ] Control Evidence Matrix.
- [ ] Quality gates.
- [ ] Demo flow.
- [ ] Expected contribution after hiring.

## 6. Final QA Hardening

Run and record evidence:

- [x] `python -m compileall .`
- [x] `python scripts/validate_project.py`
- [x] `python scripts/smoke_check.py`
- [x] `pytest -q`
- [x] `ruff check src tests scripts`
- [x] `ruff format --check src tests scripts`
- [x] `python scripts/security_scan.py`
- [x] `python scripts/generate_dependency_reports.py`
- [x] `python scripts/check_all.py`
- [x] `python scripts/streamlit_health_check.py`

Manual checks:

- [x] 8 pages load.
- [x] Mock data warning visible.
- [x] No real company logo.
- [x] No fake internal LIG branding.
- [x] No real defense-looking filenames.
- [x] No DLP bypass wording.
- [x] No DRM bypass wording.
- [x] No Destiny ECM install/replication claim.
- [x] README commands match actual project.
- [x] Screenshot links work.
- [x] Demo flow is natural.

## 7. GitHub Ready Release

Do not delete anything blindly. List targets first, then remove only clearly generated artifacts.

- [x] Confirm whether `.git` exists.
- [x] Confirm whether `git` command is available.
- [x] Remove or exclude unnecessary `temp/` only after confirming it is not needed for local Python.
- [x] Remove `__pycache__/` directories if safe for final package.
- [x] Remove `.pytest_cache/` if safe for final package.
- [x] Remove `.ruff_cache/` if safe for final package.
- [x] Confirm `.venv/` is not present or is ignored.
- [x] Confirm reference `package-lock.json` is documented as UI reference only, or remove only if safe and approved.
- [x] Confirm `data/*.csv` is not ignored.
- [x] Confirm `sbom/cyclonedx.json` exists.
- [x] Confirm `docs/dependency_licenses.md` exists.
- [x] Confirm `screenshots/` contains final screenshots.
- [x] Prepare GitHub description:

```text
Defense technology protection operations portfolio built with Python Streamlit, Mock data, DLP/DRM log review, export approval workflows, and audit evidence mapping.
```

## 8. Final Completion Definition

Do not mark the project complete until every item below is proven by current-state evidence:

- [x] 8 Streamlit pages run normally.
- [x] All Mock CSV files load normally.
- [x] Control Evidence Matrix works.
- [x] Monthly report download works.
- [x] UI looks like an enterprise security operations console.
- [x] README is complete.
- [x] At least 8 screenshots exist.
- [x] Demo script is complete.
- [x] Tests pass.
- [x] Ruff passes.
- [x] Security scan passes.
- [x] Dependency report is generated.
- [x] SBOM is generated.
- [x] Streamlit health check passes.
- [x] No real company data exists.
- [x] No real defense data exists.
- [x] No real security logs exist.
- [x] No real commercial security tool is installed or replicated.
- [x] Interview demo can be explained in 2 to 3 minutes.

## 9. Validation Evidence Log

Add one entry per major phase.

### 4A UI/UX Foundation

- Status: completed in current working state.
- Evidence:
  - `docs/uiux_implementation_plan.md` exists.
  - `docs/uiux_polish_report.md` exists.
  - Shared UI helpers exist in `src/dtpoc/ui/components.py`.
  - Shared CSS exists in `src/dtpoc/ui/styles.py`.
  - `pages/1_dashboard.py`, `pages/4_log_review.py`, and `pages/3_export_approval.py` call shared UI helpers.
- Validation reference:
  - See `docs/uiux_polish_report.md`.

### 4B Remaining UI/UX Polish

- Status: completed.
- Evidence:
  - `app.py` uses shared UI styling, page header, Mock notice, feature cards, KPI summary, demo flow, and quality gate summary.
  - `pages/2_media_inventory.py` uses shared UI styling, page header, Mock notice, KPI cards, section titles, and status badge legend.
  - `pages/5_monthly_report.py` uses shared UI styling, page header, Mock notice, KPI cards, report panel, and preserves Markdown download.
  - `pages/6_laptop_export_check.py` uses shared UI styling, page header, Mock notice, KPI cards, section titles, and status/risk badge legend.
  - `pages/7_control_evidence_matrix.py` uses KPI cards, status/risk badge legend, and keeps Destiny ECM as concept-only public reference.
  - `docs/uiux_polish_report.md` was updated with 4B details.
  - Target page load sanity check reported zero Streamlit test exceptions for all 8 pages.
  - Full 4B validation set passed.

### Interview Packaging

- Status: completed except optional PDF portfolio.
- Evidence:
  - `README.md` was rewritten for Job-Ready Portfolio v1.0.
  - `docs/demo_script.md` was updated with 2~3 minute flow, Control Evidence Matrix talking points, Destiny ECM concept-only explanation, and quality gate explanation.
  - 8 current UI screenshots were generated in `screenshots/`.
  - Screenshots were generated from the local Streamlit app after verifying expected page text and no `ModuleNotFoundError`.

### Final QA Hardening

- Status: completed.
- Evidence:
  - `compileall`, project validation, smoke check, `pytest -q`, `ruff check`, `ruff format --check`, security scan, dependency report generation, unified `check_all`, and Streamlit health check all passed on 2026-07-03.
  - `pytest -q` passed 24 tests.
  - `validate_project.py` checked 10 folders, 53 required files, and 6 Mock CSV schemas.
  - `security_scan.py` passed Bandit, detect-secrets, and `pip-audit` from the normal `.venv`; `pip-audit` reported no known vulnerabilities after upgrading `streamlit` to `1.54.0` and pinning `pillow` to `12.2.0`.
  - `streamlit_health_check.py` received HTTP 200 from `http://127.0.0.1:8501`.
  - Streamlit AppTest rendered all 8 pages with zero page exceptions.
  - 8 screenshots exist in `screenshots/` and were generated from the local Streamlit app.

### GitHub Ready Release

- Status: ready except Git initialization/upload.
- Evidence:
  - `.git` folder is not present in this workspace.
  - Git and GitHub CLI are installed. User PATH was updated for future terminals, and GitHub CLI is logged in as `monologue0917`.
  - No commit was created because this workspace has not yet been initialized as a Git repository.
  - `temp/`, `__pycache__/`, `.pytest_cache/`, and `.ruff_cache/` are excluded by `.gitignore`; `temp/` was kept because it contains the local validation Python used in this workspace.
  - `data/*.csv` is not ignored.
  - The UI reference `package-lock.json` is documented as reference-only; no Node/npm tooling was introduced.
  - `docs/dependency_licenses.md`, `sbom/cyclonedx.json`, and 8 final screenshots exist.

## 10. Context Handoff Rules

If context becomes long or a new Codex run starts:

1. Read `AGENTS.md`.
2. Summarize the 5 required project rules.
3. Read `project_roadmap_target_state.md`.
4. Read this checklist.
5. Inspect current files before trusting old progress notes.
6. Identify the first unchecked section that blocks final completion.
7. Work on that section only unless a repair is needed.
8. Update this checklist after completing each phase.
9. Run the required validations.
10. Do not claim final completion until Section 8 is fully checked.

## 11. Goal Prompt For Future Codex Runs

Use this prompt when starting or resuming the long-running goal:

```text
You are working on the repository:

defense-tech-protection-ops

Primary objective:
Finish this project all the way to Job-Ready Portfolio v1.0 for a defense technology protection / security operations role.

Before doing any work:
1. Read AGENTS.md.
2. Summarize the 5 required AGENTS.md rules.
3. Read project_roadmap_target_state.md.
4. Read docs/final_delivery_checklist.md.
5. Inspect the current repository state. Do not rely only on previous conversation memory.

Current strategic direction:
- 4A UI/UX Foundation is considered completed if current files still prove it.
- The next expected phase is 4B Remaining UI/UX Polish.
- After 4B, proceed to Interview Packaging.
- After packaging, proceed to Final QA Hardening.
- After final QA, proceed to GitHub Ready Release cleanup.

Hard constraints:
- Keep this as a Python Streamlit project.
- Do not convert to React, Next.js, Node, Electron, Tauri, or Docker.
- Do not install npm packages.
- Do not install or replicate Destiny ECM.
- Do not install real DLP/DRM/EDR/EPP/MDM/NAC/SIEM/XDR/network exchange systems.
- Do not use real company data.
- Do not use real defense data.
- Do not use real security logs.
- Keep all data as Mock data.
- Keep Mock data warnings visible.
- Do not use real company logos.
- Do not use fake internal LIG branding.
- Do not make the UI look like a hacker/cyberpunk tool.
- Do not change CSV schemas unless explicitly approved.

Tool and installation policy:
- Do not let missing useful tools become a bottleneck.
- If a lightweight, safe, open-source tool is genuinely needed for the final portfolio, evaluate it briefly and install/add it when justified.
- Prefer tools already installed in the environment.
- Prefer Python-native tools.
- Put app runtime dependencies in requirements.txt only when the Streamlit app needs them.
- Put testing, linting, screenshot, PDF, packaging, browser automation, security, or release tools in requirements-dev.txt when possible.
- Document any added tool and why it was needed.
- Run validation after adding or using a tool.
- If installation needs network access or sandbox escalation, request approval with a clear reason.
- This policy does not permit Node/npm, React/Next.js conversion, Docker conversion, real security products, Destiny ECM installation/replication, offensive tooling, or real data.

Execution rule:
Work phase by phase using docs/final_delivery_checklist.md as the progress tracker.
After each phase:
- update docs/final_delivery_checklist.md,
- run the required validation commands,
- repair failures minimally,
- record validation evidence,
- continue to the next unchecked phase.

Do not mark the overall project complete until every final completion item in docs/final_delivery_checklist.md Section 8 is proven by current-state evidence.

Next likely task:
4B Remaining UI/UX Polish for:
- app.py
- pages/2_media_inventory.py
- pages/5_monthly_report.py
- pages/6_laptop_export_check.py
- pages/7_control_evidence_matrix.py

4B requirements:
- apply the existing shared UI system consistently,
- preserve all data loading and business logic,
- preserve CSV schemas,
- preserve downloads,
- preserve Mock warnings,
- keep enterprise security operations dashboard style,
- update docs/uiux_polish_report.md and docs/final_delivery_checklist.md,
- run full validation.

Required validation set for major phases:
- python -m compileall .
- python scripts/validate_project.py
- python scripts/smoke_check.py
- pytest -q
- ruff check src tests scripts
- ruff format --check src tests scripts
- python scripts/security_scan.py
- python scripts/generate_dependency_reports.py
- python scripts/check_all.py
- python scripts/streamlit_health_check.py

If validation fails:
- enter REPAIR,
- make the smallest safe fix,
- rerun the failed check,
- do not do destructive rollback without explicit user approval.

Final deliverable:
A polished, audit-ready, mock-data-only, interview-ready Streamlit portfolio that can be explained in 2 to 3 minutes and satisfies docs/final_delivery_checklist.md Section 8.
```
