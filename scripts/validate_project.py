from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from dtpoc.data.loader import load_csv
from dtpoc.data.schemas import MOCK_FILE_SCHEMAS
from dtpoc.data.validators import validate_all_mock_file_values, validate_required_columns

REQUIRED_FOLDERS = [
    "data",
    "docs",
    "obsidian_vault",
    "pages",
    "reports",
    "src/dtpoc",
    "tests",
    "scripts",
    "screenshots",
    "sbom",
]

REQUIRED_FILES = [
    "app.py",
    "README.md",
    "requirements.txt",
    "requirements-dev.txt",
    "pyproject.toml",
    "run_windows.bat",
    ".gitignore",
    "pages/1_dashboard.py",
    "pages/2_media_inventory.py",
    "pages/3_export_approval.py",
    "pages/4_log_review.py",
    "pages/5_monthly_report.py",
    "pages/6_laptop_export_check.py",
    "pages/7_control_evidence_matrix.py",
    "data/mock_control_evidence_matrix.csv",
    "docs/portfolio_summary.md",
    "docs/system_design.md",
    "docs/data_dictionary.md",
    "docs/demo_script.md",
    "docs/project_goal.md",
    "docs/control_evidence_matrix.md",
    "docs/tooling_decision_matrix.md",
    "docs/tooling_scenario_matrix.md",
    "docs/real_world_tool_mapping.md",
    "docs/security_quality_gate.md",
    "docs/dependency_licenses.md",
    "docs/sbom.md",
    "docs/environment_setup.md",
    "docs/quality_gate_report.md",
    "docs/refactoring_report.md",
    "sbom/cyclonedx.json",
    "reports/monthly_security_report_sample.md",
    "tests/test_rules.py",
    "tests/test_data_loader.py",
    "tests/test_report_builder.py",
    "tests/test_metrics.py",
    "tests/test_labels.py",
    "tests/test_schema_validator.py",
    "tests/test_control_evidence_matrix.py",
    "obsidian_vault/00_직무분석.md",
    "obsidian_vault/01_LIG_DA_정보보호활동.md",
    "obsidian_vault/02_방산기술보호_자가진단표.md",
    "obsidian_vault/03_저장매체관리.md",
    "obsidian_vault/04_자료반출통제.md",
    "obsidian_vault/05_DLP_DRM_망연계_로그점검.md",
    "scripts/bootstrap_windows.ps1",
    "scripts/bootstrap_windows.bat",
    "scripts/check_all.py",
    "scripts/check_all_windows.bat",
    "scripts/streamlit_health_check.py",
    "scripts/security_scan.py",
    "scripts/generate_dependency_reports.py",
    ".pre-commit-config.yaml",
]


def main() -> int:
    errors: list[str] = []

    for folder in REQUIRED_FOLDERS:
        if not (ROOT / folder).is_dir():
            errors.append(f"Missing folder: {folder}")

    for file_path in REQUIRED_FILES:
        if not (ROOT / file_path).is_file():
            errors.append(f"Missing file: {file_path}")

    for filename, required_columns in MOCK_FILE_SCHEMAS.items():
        path = ROOT / "data" / filename
        if not path.is_file():
            errors.append(f"Missing data file: {filename}")
            continue
        df = load_csv(filename)
        missing = validate_required_columns(df, required_columns)
        if missing:
            errors.append(f"{filename} missing columns: {', '.join(missing)}")

    value_errors = validate_all_mock_file_values()
    for filename, messages in value_errors.items():
        for message in messages:
            errors.append(f"{filename} invalid values: {message}")

    if errors:
        print("Project validation failed.")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Project validation passed.")
    print(
        f"Checked {len(REQUIRED_FOLDERS)} folders, {len(REQUIRED_FILES)} files, "
        f"and {len(MOCK_FILE_SCHEMAS)} Mock CSV schemas."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
