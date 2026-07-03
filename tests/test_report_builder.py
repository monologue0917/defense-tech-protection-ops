from __future__ import annotations

from dtpoc.config import APP_TITLE
from dtpoc.reports.builder import generate_monthly_markdown_report


def test_monthly_markdown_report_generation_returns_string() -> None:
    report = generate_monthly_markdown_report("2026-07", {"total_exports": 3})
    assert isinstance(report, str)


def test_report_contains_project_name() -> None:
    report = generate_monthly_markdown_report("2026-07")
    assert APP_TITLE in report


def test_report_contains_mock_data_notice() -> None:
    report = generate_monthly_markdown_report("2026-07")
    assert "Mock data" in report
