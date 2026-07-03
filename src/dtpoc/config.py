"""Project-wide configuration constants."""

from __future__ import annotations

from pathlib import Path

APP_TITLE = "Defense-Tech Protection Ops Center"
APP_SUBTITLE = "방산기술보호 자료반출·저장매체 보안운영 대시보드"

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
DOCS_DIR = PROJECT_ROOT / "docs"
REPORTS_DIR = PROJECT_ROOT / "reports"
PAGES_DIR = PROJECT_ROOT / "pages"

MOCK_DATA_WARNING = (
    "This portfolio uses Mock data only. It does not include real company data, "
    "real defense data, real security logs, or real internal system information."
)
