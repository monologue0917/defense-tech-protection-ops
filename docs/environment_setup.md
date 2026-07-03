# Environment Setup

## Recommended Runtime

- Python 3.10 or newer
- Windows PowerShell or cmd
- Local `.venv` environment

This project is a Python Streamlit portfolio. Node/npm, Docker, React, Next.js,
Electron, Tauri, and production SOC tools are not required.

## Bootstrap on Windows

From the repository root:

```powershell
.\scripts\bootstrap_windows.ps1
```

If PowerShell execution policy blocks the script, use:

```bat
scripts\bootstrap_windows.bat
```

The bootstrap script checks Python, creates `.venv`, upgrades pip, installs
runtime dependencies, installs this repository as an editable local package with
`pip install -e .`, and then installs development dependencies.

Editable install is important because the app and scripts import shared helpers
from `src/dtpoc`.

## Run the App

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Default URL:

```text
http://localhost:8501
```

If port 8501 is busy:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py --server.port 8502
```

## Run All Checks

```bat
scripts\check_all_windows.bat
```

Or directly:

```powershell
.\.venv\Scripts\python.exe scripts\check_all.py
```

## Streamlit Health Check

```powershell
.\.venv\Scripts\python.exe scripts\streamlit_health_check.py
```

The script tries port 8501 first and then 8502. It starts Streamlit, checks for
HTTP 200, and terminates the process.

## UI Screenshot Capture

```powershell
.\.venv\Scripts\python.exe scripts\capture_screenshots.py
```

The script starts Streamlit if needed, opens local Chrome or Edge through the
Chrome DevTools Protocol, and regenerates the 8 portfolio screenshots in
`screenshots/`. It does not use Node/npm, Playwright, Docker, or real security
tools.

## Python PATH Issues

Check:

```powershell
python --version
where python
```

If Python is missing, install Python 3.10+ from the official Python source or use
a documented portable Python fallback for validation. Do not install Node/npm or
Docker to solve a Python PATH problem.

## PowerShell Execution Policy

Check:

```powershell
Get-ExecutionPolicy -List
```

Use the batch wrapper if script execution is blocked. Avoid changing global
machine policy for this portfolio.

## Offline Install

If pip cannot reach the internet, use a machine with internet access to prepare a
wheel cache, or retry in a connected environment. Do not remove required
dependencies to make an offline install pass.

## Why Node/npm Is Not Used

The UI reference folder is only design inspiration. The real app is Streamlit.
No npm packages are needed and no Node tooling should be introduced.

## Why Heavy Tools Are Not Installed

Tools such as Wazuh, Docker, Appsmith, NocoDB, osquery, and production SIEM/XDR
platforms would distract from the portfolio goal. This repository demonstrates
workflow understanding with Mock data, local validation, and lightweight Python
quality gates.

## Why Commercial Security Tools Are Not Installed

Public security-operation references such as Destiny ECM, DLP, DRM, EDR/EPP,
MDM, NAC, vulnerability diagnosis tools, and network exchange systems are treated
as real-world context only.

They are not installed because this repository is:

- a job-ready portfolio, not a production system
- a local Streamlit app, not an enterprise security platform
- based only on Mock data
- designed to avoid real company data, real defense data, and real security logs
- focused on workflow understanding: approval, control, evidence, log review, and reporting

Destiny ECM is represented only as a document centralization / document control
concept: access control, sharing history, document use history, export approval,
and audit evidence. It is not installed, replicated, or described as an internal
configuration.

## Excel And PowerPoint

Excel and PowerPoint are practical tools in security operations and interviews,
but they are not runtime dependencies. This project represents Excel-style work
through CSV files, Markdown reports, and `openpyxl` support. PowerPoint can be
used later for a demo deck or screenshot-based interview explanation, outside the
app runtime.
