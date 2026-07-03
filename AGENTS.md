# AGENTS.md — Deterministic Agent Operating Spec

> Repository: `defense-tech-protection-ops`  
> Project type: Python + Streamlit local portfolio application  
> Target role: Defense technology protection / security operations  
> Goal: Job-Ready Portfolio v1.0, not an MVP  
> Agent targets: Codex, Claude Code, Cursor Agent, and compatible coding agents  
> Strictness: High. Mock-data-only. No real company, defense, or security-log data.

---

## 0. Instruction Load Verification

Before any major work, the agent must prove that this file was loaded by summarizing the project rules in 5 bullets.

The summary must mention:

1. This is a Python Streamlit project.
2. All data is Mock data only.
3. Real company data, real defense data, and real security logs are forbidden.
4. React, Node, Docker, Electron, Tauri, and real security products are forbidden unless explicitly re-approved.
5. Validation gates must be run according to task type.

If the agent cannot summarize these rules, stop and inspect `AGENTS.md` again.

### 0.1 Codex instruction discovery model

Codex project instructions are loaded hierarchically. The agent should expect a
chain of guidance from global Codex home files and then project files from the
repository root down to the current working directory. In each directory, an
`AGENTS.override.md` takes precedence over `AGENTS.md`.

Rules for this repository:

- Treat the closest applicable instruction file as the most specific guidance.
- Keep this file concise enough to fit the default combined project-doc budget
  of 32 KiB.
- Do not treat AGENTS.md as a security boundary. Sandbox mode, approval policy,
  OS permissions, and user confirmation still control what can actually run.
- If a nested `AGENTS.override.md` appears later, inspect it before editing files
  in that subtree.

---

## 1. System Metadata

```yaml
agent_spec_version: "2026.4.1"
repository: "defense-tech-protection-ops"
architecture: "single-repo local Streamlit app"
runtime: "Python 3.10+"
package_layout: "src-layout package: src/dtpoc"
data_layer: "Mock CSV files only"
production_integrations: false
real_security_tooling: false
strictness: "high"
destructive_rollback: "forbidden without explicit user approval"
max_repair_loops: 3
```

---

## 2. Mission

This repository is a job-ready portfolio for a defense technology protection / security operations role.

It must demonstrate practical understanding of:

- Secure media inventory management
- Export approval workflows
- Laptop and secure media export checks
- DLP/DRM Mock log review
- Monthly security report generation
- Audit/evidence management
- Document centralization / document control concepts
- Security quality gates, dependency transparency, and Mock-data governance

The project should look and behave like a serious enterprise security operations and compliance dashboard, not a hacking tool.

---

## 3. Non-Negotiable Constraints

### 3.1 Data and security

Never introduce:

- Real company data
- Real defense data
- Real military or weapon-system details
- Real DLP/DRM/EDR/MDM/NAC logs
- Real employee names
- Real device IDs
- Real approval IDs
- Real internal system names
- Real partner or supplier names
- Real confidential-looking document titles

Always keep:

- Mock data disclaimers
- Generic file names such as `test_result_mock.xlsx`
- Generic names, departments, IDs, and approval numbers
- Documentation that this is a portfolio system, not a production system

Forbidden features:

- DRM bypass
- DLP bypass
- Exploit automation
- Malware tooling
- Credential harvesting
- Offensive security tooling
- Any UI or wording that implies real internal access

### 3.2 Technology stack

Keep:

- Python
- Streamlit
- Pandas
- Mock CSV
- `src/dtpoc` shared modules
- Local execution

Do not convert to:

- React
- Next.js
- Node/npm
- Electron
- Tauri
- Docker
- Production web app
- Real SIEM/XDR platform

Do not install:

- Destiny ECM
- Real DLP/DRM/EDR/EPP/MDM/NAC products
- Real network exchange systems
- Wazuh
- Appsmith
- NocoDB
- osquery
- Great Expectations
- Production SIEM/XDR platforms

Represent real-world tools only as concepts, Mock data, documentation, or evidence-mapping rows.

---

## 4. Deterministic Workflow State Machine

Every substantive task must follow this state machine.

```text
[IDLE] -> [DISCOVERY] -> [PLAN] -> [EXECUTE] -> [VERIFY] -> [REPAIR if needed] -> [DONE]
```

### 4.1 IDLE

Allowed:

- Read user request
- Determine task type
- Identify risk class

Forbidden:

- Editing files
- Running broad commands
- Installing packages

Required output:

- Task type
- Initial risk class
- Whether the work is docs-only, source, data, UI, tooling, or packaging

Transition: move to DISCOVERY when the task is understood.

### 4.2 DISCOVERY

Allowed:

- Inspect relevant files
- Run read-only commands
- Check `git status`
- Search code with `rg`, `grep`, or equivalent
- Inspect tests and docs

Forbidden:

- Editing code
- Moving files
- Installing packages
- Changing schemas

Required output for major tasks:

- Relevant files found
- Suspected change scope
- Risk class

Transition: move to PLAN after the relevant files, constraints, and risk class
are known. Move directly to DONE only for read-only answers.

### 4.3 PLAN

Allowed:

- Propose a concise implementation plan
- List files expected to change
- Identify validation gates

Forbidden:

- Starting edits before the change scope is clear
- Promising schema, dependency, page-name, or architecture changes without
  checking the required approval class

Required user acknowledgement if the task touches:

- CSV schemas
- Page names
- App architecture
- Dependency changes
- Validation pipeline
- Real-world tool mapping
- Mock-data policy
- AGENTS.md operating rules

Required output:

- Planned files to edit
- Validation commands to run or explicitly skip
- Approval needs, if any

Transition: move to EXECUTE after the plan is clear and any required approval is
resolved.

### 4.4 EXECUTE

Allowed:

- Apply targeted diffs
- Create requested files
- Refactor duplicated logic into `src/dtpoc`
- Update tests with changed logic

Forbidden:

- Rewriting large files unnecessarily
- Removing Mock data warnings
- Adding unsupported dependencies
- Changing CSV schemas without approval
- Adding real integrations
- Introducing TODO placeholders as final code
- Swallowing exceptions silently

Rules:

- Prefer small patches.
- Never replace an entire large file when a targeted edit is enough.
- Keep pages working.
- Preserve filenames unless instructed.

Required output during long tasks:

- Short progress updates
- Any scope change discovered during editing

Transition: move to VERIFY when edits are complete and no known required file is
missing.

### 4.5 VERIFY

Run the validation gates required by the task type. If verification passes, move to DONE. If verification fails, move to REPAIR.

Allowed:

- Run required checks from the validation matrix
- Run narrow sanity checks for docs-only changes
- Inspect generated artifacts

Forbidden:

- Claiming success from compile-only checks when runtime or page checks are required
- Hiding skipped checks

Required output:

- Commands run
- Pass/fail status
- Explicit reason for skipped checks

Transition: move to DONE when the required evidence proves completion. Move to
REPAIR when a relevant check fails.

### 4.6 REPAIR

Allowed:

- Inspect error logs
- Make minimal fixes
- Re-run failed checks

Forbidden:

- Destructive rollback such as `git checkout -- .` without explicit user approval
- Infinite repair loops
- Broad rewrites
- Hiding failed checks

Maximum repair loops: 3.

If failures remain after 3 repair loops:

1. Stop.
2. Report exact failing command.
3. Summarize error.
4. Propose next fix.
5. Do not keep guessing.

Transition: move back to VERIFY after each minimal repair. Move to DONE only
when the failing evidence is resolved. Stop after 3 failed repair loops.

### 4.7 DONE

Allowed:

- Summarize completed work
- Report validation evidence
- Name skipped checks and remaining risks
- Recommend the next project step

Forbidden:

- Claiming completion when required evidence is missing
- Hiding skipped checks
- Starting a new task without a new request

Required output:

- Files created
- Files modified
- Files moved/deleted, if any
- Validation results
- Skipped checks with reasons
- Remaining risks
- Next recommended step

Transition: DONE is terminal for the current task. A new user request returns to
IDLE.

Keep final reports concise unless the user asks for deep analysis.

### 4.8 Failure Recovery Policy

Recovery must be conservative and evidence-driven.

Rules:

- Maximum repair loop: 3.
- Preserve error logs or summarize the exact failing output before changing code.
- Make the smallest plausible fix for the observed failure.
- Re-run the failed check before expanding the fix.
- Do not use destructive rollback commands such as `git checkout -- .`,
  `git reset --hard`, or broad file deletion without explicit user approval.
- Do not erase user changes to make tests pass.
- If a third repair attempt fails, halt and report the blocker, failing command,
  current hypothesis, and safest next step.

---

## 5. Change Risk Classification

### LOW risk

Examples:

- Documentation only
- Comments
- README wording
- Test-only additions
- Non-behavioral refactoring with tests

Approval requirement:

- No special approval required if the request clearly asks for the change.
- Still inspect relevant files before editing.

Minimum validation:

```text
python -m compileall .
ruff check src tests scripts
```

### MEDIUM risk

Examples:

- Refactoring page logic into `src/dtpoc`
- UI polish without behavior change
- Report builder refactor
- Test and script updates

Approval requirement:

- No separate approval required when the user requested the task and constraints
  remain intact.
- Report the planned files and validation gates before substantial edits.

Minimum validation:

```text
python -m compileall .
python scripts/validate_project.py
python scripts/smoke_check.py
pytest -q
ruff check src tests scripts
```

### HIGH risk

Examples:

- Dependencies
- Validation pipeline
- App architecture
- CSV schemas
- Page names
- AGENTS.md operating policy
- Mock data structure
- Security scan behavior

Approval requirement:

- Explicit user confirmation required before implementation.
- If confirmation is absent, stop at analysis and explain the risk.

Minimum validation:

```text
python -m compileall .
python scripts/validate_project.py
python scripts/smoke_check.py
pytest -q
ruff check src tests scripts
ruff format --check src tests scripts
python scripts/security_scan.py
python scripts/generate_dependency_reports.py
python scripts/check_all.py
```

### BLOCKED without explicit strategic approval

Examples:

- Real company data
- Real defense data
- Real security logs
- Real DLP/DRM/EDR/MDM/NAC integration
- Destiny ECM installation or replication
- React/Node/Docker/Electron/Tauri conversion
- Offensive security tooling
- DLP/DRM bypass workflows

Default action:

- Refuse to implement directly.
- Explain conflict.
- Offer safe Mock/concept alternative.
- Continue only if the user gives explicit strategic approval and the safe scope
  still preserves Mock-only portfolio boundaries.

---

## 6. Validation Gate Matrix

| Task type | Required checks |
|---|---|
| Docs only | `python -m compileall .` if Python touched; otherwise file sanity |
| Source logic | `compileall`, `validate_project`, `smoke_check`, `pytest`, `ruff` |
| Tests | `pytest -q`, `ruff check src tests scripts` |
| Streamlit pages | source checks + `streamlit_health_check` |
| Tooling/dependencies | source checks + `security_scan`, `generate_dependency_reports`, `check_all` |
| UI polish | `compileall`, `validate_project`, `smoke_check`, `streamlit_health_check` |
| Data/CSV changes | `validate_project`, `smoke_check`, `pytest`, inspect schema |
| Final packaging | all checks + health check + README review |

Canonical commands:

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

`pip-audit` may be advisory if network or environment constraints prevent completion. Document the reason.

---

## 7. Current Architecture

Expected structure:

```text
defense-tech-protection-ops/
├─ app.py
├─ README.md
├─ AGENTS.md
├─ requirements.txt
├─ requirements-dev.txt
├─ pyproject.toml
├─ run_windows.bat
├─ .gitignore
├─ src/dtpoc/
├─ pages/
├─ data/
├─ docs/
├─ reports/
├─ obsidian_vault/
├─ tests/
├─ scripts/
├─ screenshots/
└─ sbom/
```

Expected pages:

```text
app.py
pages/1_dashboard.py
pages/2_media_inventory.py
pages/3_export_approval.py
pages/4_log_review.py
pages/5_monthly_report.py
pages/6_laptop_export_check.py
pages/7_control_evidence_matrix.py
```

Expected Mock CSVs:

```text
data/mock_media_inventory.csv
data/mock_export_requests.csv
data/mock_dlp_logs.csv
data/mock_drm_logs.csv
data/mock_laptop_export.csv
data/mock_control_evidence_matrix.csv
```

If actual structure differs, inspect before modifying.

---

## 8. Page Responsibilities

- `app.py`: Home / Project Overview, Mock data policy, local execution, page/file status
- `pages/1_dashboard.py`: overall security operations dashboard
- `pages/2_media_inventory.py`: media inventory management
- `pages/3_export_approval.py`: export approval workflow
- `pages/4_log_review.py`: DLP/DRM Mock log review and approval cross-check
- `pages/5_monthly_report.py`: Markdown security report generation
- `pages/6_laptop_export_check.py`: laptop and secure media export check
- `pages/7_control_evidence_matrix.py`: control area to Mock evidence mapping,
  current status, risk level, action needed, and concept-only real-world
  reference notes

---

## 9. Shared Module Rules

### Data loading

Use `src/dtpoc/data/loader.py`.

Expected functions:

```python
load_media_inventory()
load_export_requests()
load_dlp_logs()
load_drm_logs()
load_laptop_export()
load_control_evidence_matrix()
```

Rules:

- Safe empty DataFrame fallback
- Preserve date parsing
- No CSV schema mutation

### Domain rules

Use `src/dtpoc/domain/rules.py`.

Expected pure functions:

```python
is_blank(value)
has_personal_mail(value)
classify_media_status(row)
classify_export_request(row)
classify_dlp_event(row)
classify_drm_event(row)
classify_laptop_export_check(row)
```

Do not duplicate business rules in pages.

### Metrics

Use `src/dtpoc/domain/metrics.py`.

Expected functions:

```python
safe_count(df)
count_eq(df, column, value)
count_in(df, column, values)
count_blank(df, column)
```

### Labels

Use `src/dtpoc/domain/labels.py`.

Avoid redefining status/risk/action label dictionaries in pages.

### Reports

Use `src/dtpoc/reports/builder.py`.

Reports must include:

- Project name
- Mock data notice
- Month
- Summary metrics
- Review-required tables
- Improvement actions

### UI helpers

Use `src/dtpoc/ui/components.py` and `src/dtpoc/ui/styles.py`.

Do not apply major UI polish unless the task is explicitly a UI task.

---

## 10. Dependency Policy

### Runtime dependencies

`requirements.txt` should remain runtime-only:

```text
streamlit
pandas
duckdb
plotly
openpyxl
PyYAML
python-dateutil
tabulate
pydantic
```

### Development dependencies

`requirements-dev.txt` may include:

```text
ruff
pytest
pytest-cov
pre-commit
bandit
pip-audit
detect-secrets
pip-licenses
cyclonedx-bom
```

Rules:

- Do not add new dependencies without checking current requirements.
- Prefer existing dependencies.
- Add lightweight dev-only tools only to `requirements-dev.txt`.
- Do not add npm packages.
- Do not add UI component libraries unless explicitly requested and justified.
- Document any dependency change in final report.

---

## 11. Mock Data Governance

Rules:

- Commit Mock CSV files.
- Do not ignore `data/*.csv`.
- Preserve schemas unless user explicitly approves schema change.
- Use generic names and IDs.
- Avoid realistic military/weapon filenames.
- Avoid real company or partner names.

If adding new data, update:

- `docs/data_dictionary.md`
- `scripts/validate_project.py`
- tests
- report builder, if needed

---

## 12. Real-World Tool Mapping

Real-world tools are references, not installed products.

### Destiny ECM

Public vendor material indicates LIG Defense & Aerospace adopted Cyberdigm Destiny ECM as a document centralization / enterprise content management solution.

In this project:

- Do not install Destiny ECM.
- Do not replicate Destiny ECM.
- Do not claim internal knowledge.
- Represent it conceptually as:
  - document centralization
  - access control
  - sharing history
  - export approval
  - document use history
  - evidence management

Safe phrasing:

```text
Public material indicates document centralization is relevant. I represented it conceptually as a control layer for document access, sharing, export approval, and evidence management using Mock data.
```

Unsafe phrasing:

```text
I used LIG's Destiny ECM.
I know LIG's internal ECM configuration.
I replicated LIG's document centralization system.
```

Other real-world tools such as DLP, DRM, EDR/EPP, MDM, NAC, 망연계, vulnerability scanners, and SIEM/XDR platforms must remain conceptual or Mock-only.

---

## 13. UI/UX Rules

Target style:

```text
Enterprise security operations dashboard
Audit/compliance-ready
Light background
Navy/blue accents
White cards
Clean KPI cards
Status badges
Risk badges
Dense but readable tables
Korean labels
```

Avoid:

```text
Cyberpunk
Hacker terminal
Neon green on black
Weapon imagery
Real logos
Fake LIG internal branding
DLP bypass wording
DRM bypass wording
```

Stitch UI references are inspiration only. Do not introduce Node/React because a UI reference folder contains `package.json`.

---

## 14. Anti-Hallucination Guardrails

```json
{
  "data_policy": {
    "real_company_data": "forbidden",
    "real_defense_data": "forbidden",
    "real_security_logs": "forbidden",
    "mock_data_required": true
  },
  "architecture_policy": {
    "streamlit_python_required": true,
    "react_node_conversion": "blocked",
    "docker_conversion": "blocked",
    "heavy_security_platforms": "blocked"
  },
  "coding_policy": {
    "no_final_todos": true,
    "no_unjustified_dependencies": true,
    "no_silent_exception_swallowing": true,
    "no_broad_rewrites_without_plan": true
  },
  "verification_policy": {
    "run_relevant_checks": true,
    "document_skipped_checks": true,
    "max_repair_loops": 3
  }
}
```

Do not invent internal facts about LIG, Destiny ECM, or security systems. If unsure, document uncertainty and keep implementation Mock/conceptual.

---

## 15. Context Budget Discipline

Do:

- Read relevant files first.
- Prefer diffs and summaries.
- Keep final responses concise.
- Report exact validation commands.
- Mention only changed files.
- Use existing docs instead of repeating large explanations.

Do not:

- Paste huge unchanged files in final reports.
- Rewrite large files unnecessarily.
- Add generic best-practice essays.
- Mix unrelated tasks.
- Expand AGENTS.md endlessly.

If a workflow repeats, consider a Skill instead of growing this file.

---

## 16. Conflict Handling

If a user request conflicts with this spec:

1. Explain the conflict.
2. Explain the project risk.
3. Offer a safe alternative.
4. Ask for explicit confirmation before high-risk implementation.

Never execute destructive or architecture-changing actions immediately.

---

## 17. Security Boundary Note

AGENTS.md is guidance, not a hard security boundary.

Actual execution control depends on:

- Codex sandbox settings
- approval policy
- OS permissions
- user confirmation
- validation scripts

Do not rely on text instructions alone to prevent destructive actions. When in doubt, choose non-destructive inspection and ask.

---

## 18. Task Routing

### Architecture/refactoring

Read:

```text
src/dtpoc/
pages/
tests/
scripts/
docs/refactoring_report.md
```

### Tooling/environment

Read:

```text
requirements.txt
requirements-dev.txt
pyproject.toml
scripts/
docs/tooling_decision_matrix.md
docs/tooling_scenario_matrix.md
docs/environment_setup.md
docs/quality_gate_report.md
docs/security_quality_gate.md
```

### UI/UX

Read:

```text
app.py
pages/
src/dtpoc/ui/
docs/uiux_implementation_plan.md
reading_checklist_uiux_reference.md
```

### Domain/business logic

Read:

```text
src/dtpoc/domain/rules.py
src/dtpoc/domain/labels.py
src/dtpoc/domain/metrics.py
docs/data_dictionary.md
obsidian_vault/
```

### Reports

Read:

```text
src/dtpoc/reports/builder.py
pages/5_monthly_report.py
reports/monthly_security_report_sample.md
docs/demo_script.md
```

---

## 19. Skills Escalation Policy

Do not create Skills unless requested or the workflow repeats.

Good future Skill candidates:

```text
.agents/skills/streamlit-ui-polish/SKILL.md
.agents/skills/control-evidence-matrix/SKILL.md
.agents/skills/final-packaging/SKILL.md
.agents/skills/screenshot-capture/SKILL.md
```

Create a Skill when:

- A workflow repeats across multiple tasks.
- The workflow has stable steps.
- Keeping it in AGENTS.md would exceed useful context.
- The task is specialized enough to load only when needed.

---

## 20. Git and Change Review

Before major changes:

```text
git status
```

Do not:

- Run `git add .` blindly.
- Commit unless user asks.
- Use destructive rollback without approval.
- Delete files without listing them first.

After changes, report:

- Created files
- Modified files
- Moved files
- Deleted files
- Validation results
- Remaining risks

---

## 21. Done Definition

A task is done only when:

- Requested changes exist.
- Existing pages still work or skipped checks are documented.
- Mock data policy is preserved.
- No real/security-sensitive data was introduced.
- Relevant tests/checks passed.
- Final report includes changed files, validation results, skipped checks, remaining risks, and next step.

For project-level changes:

```text
python -m compileall .
python scripts/validate_project.py
python scripts/smoke_check.py
pytest -q
ruff check src tests scripts
python scripts/check_all.py
```

For Streamlit page/UI changes:

```text
python scripts/streamlit_health_check.py
```

For tooling/security changes:

```text
python scripts/security_scan.py
python scripts/generate_dependency_reports.py
```

---

## 22. Known Environment Notes

- Windows-friendly workflow is expected.
- Python 3.10+ is required.
- Portable Python may be used.
- Some environments may lack `venv`.
- `pip-audit` may be advisory under network/environment constraints.
- Empty or reference-only `package-lock.json` files must not trigger Node adoption.

---

## 23. Updating This File

Update `AGENTS.md` when:

- The repo structure changes materially.
- Verification commands change.
- A new recurring failure pattern appears.
- A new project-level rule is needed.
- A real-world reference tool is added conceptually.
- A workflow should be moved to a Skill.

Keep this file under 32 KiB unless the user explicitly approves a larger strategy.
