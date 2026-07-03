# Tooling Scenario Matrix

Use this matrix when the project does not run cleanly on a Windows review
machine. The guiding rule is simple: fix the Python Streamlit environment; do
not solve setup problems by adding Node, Docker, commercial security products,
or real company data.

| # | Scenario | Symptom | Likely cause | Command to check | Recommended fix | What not to do |
|---:|---|---|---|---|---|---|
| 1 | Windows PC has Python 3.10+ in PATH | `python --version` shows 3.10 or newer | Normal environment | `python --version` | Run `scripts\bootstrap_windows.bat`, then `scripts\check_all_windows.bat`. | Do not install Node/npm. |
| 2 | Windows PC has no Python in PATH | `python` is not recognized | Python not installed or PATH missing | `where python` | Install Python 3.10+ from the official source or use a documented portable Python fallback. | Do not use random installers. |
| 3 | Only Microsoft Store Python alias exists | Python command opens Store or prints alias behavior | Windows app execution alias | `where python` | Disable Store alias or install real Python 3.10+. | Do not assume dependencies are installed. |
| 4 | Portable Python is used | Python exists under a local temp/tool folder | PATH is unavailable | `path\to\python.exe --version` | Use that interpreter explicitly for checks. | Do not commit portable Python into the repo. |
| 5 | pip is missing | `No module named pip` | Minimal Python install | `python -m pip --version` | Run `python -m ensurepip --upgrade` if available, or use a standard Python installer. | Do not download unofficial package managers. |
| 6 | virtualenv creation fails | `.venv` is not created | `venv` module missing or permissions issue | `python -m venv .venv` | Use a standard Python distribution with venv support. | Do not install dependencies system-wide unless intentional. |
| 7 | PowerShell execution policy blocks scripts | `.ps1 cannot be loaded` | Local policy blocks script execution | `Get-ExecutionPolicy -List` | Use `scripts\bootstrap_windows.bat` or run PowerShell with `-ExecutionPolicy Bypass` for this repo script. | Do not weaken machine policy permanently. |
| 8 | Streamlit port 8501 is already in use | Browser cannot open app or server reports busy port | Another process uses port 8501 | `netstat -ano \| findstr :8501` | Run Streamlit on 8502 or use `scripts\streamlit_health_check.py`. | Do not kill unknown processes blindly. |
| 9 | No internet / pip install fails | pip cannot download packages | Offline or blocked network | `python -m pip install -r requirements.txt` | Retry on a networked machine or use a prepared wheel cache. | Do not remove required dependencies to make install pass. |
| 10 | `package-lock.json` exists in UI reference folder | A Node lockfile appears in reference material | Stitch/reference export included Node files | `dir "UI,UX 레퍼런스 그냥 레퍼런스임!!"` | Ignore it; the folder is reference-only. | Do not run `npm install`. |
| 11 | npm packages are suggested by reference files | Reference README mentions frontend tooling | Reference app is not the target app | `rg "npm|vite|react" "UI,UX 레퍼런스 그냥 레퍼런스임!!"` | Treat reference files as design inspiration only. | Do not convert to React/Next.js. |
| 12 | Streamlit page import error | Page fails when opened | Missing dependency or import path issue | `python -m streamlit run app.py` | Run bootstrap, then run `python scripts\check_all.py` to isolate import errors. | Do not rewrite pages before isolating the cause. |
| 13 | CSV file missing | Page shows empty data or validation fails | Required Mock CSV removed | `dir data` | Restore required Mock CSV files. | Do not replace with real company data. |
| 14 | CSV required column missing | Validation reports missing column | CSV schema drift | `python scripts\validate_project.py` | Restore the required column or plan a schema migration. | Do not silently ignore missing evidence fields. |
| 15 | pytest not found | `pytest` is not recognized | Dev dependencies missing | `python -m pytest -q` | Install `requirements-dev.txt` into `.venv`. | Do not skip tests in final validation. |
| 16 | ruff not found | `ruff` is not recognized | Dev dependencies missing | `python -m ruff check src tests scripts` | Install `requirements-dev.txt` into `.venv`. | Do not add black/isort just to replace ruff. |
| 17 | User tries to install Destiny ECM or real DLP/DRM tools | Setup scope becomes commercial/security-platform work | Confusing real-world reference with portfolio implementation | `type docs\tooling_decision_matrix.md` | Keep them documented as conceptual references only. | Do not install, clone, replicate, or claim internal access. |
| 18 | User tries to add Node/React because UI reference contains `package.json` | npm install or frontend migration is suggested | Reference app files are mistaken for project runtime | `dir "UI,UX 레퍼런스 그냥 레퍼런스임!!"` | Keep Streamlit; use references only for visual direction later. | Do not add Node/npm packages. |
| 19 | User tries to use real company data | Data sensitivity and confidentiality risk | Portfolio pressure or mistaken realism | `rg "real|internal|LIG" data docs` | Use synthetic Mock data and clear disclaimers. | Do not add real employee, company, defense, or partner data. |
| 20 | User tries to add real security logs | Logs may contain sensitive infrastructure/user details | Mistaking operational authenticity for portfolio value | `dir data` | Convert patterns into generic Mock logs instead. | Do not commit real DLP/DRM/EDR/MDM/NAC/SIEM logs. |

## Recovery Order

When multiple things are broken, fix in this order:

1. Confirm Python 3.10+ works.
2. Create or repair `.venv`.
3. Install runtime and development requirements.
4. Run `python scripts\validate_project.py`.
5. Run `python scripts\check_all.py`.
6. Run `python scripts\streamlit_health_check.py`.

Only after these pass should UI work or feature work continue.
