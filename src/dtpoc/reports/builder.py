"""Markdown report builder for portfolio demonstrations."""

from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime

from dtpoc.config import APP_TITLE, MOCK_DATA_WARNING


def generate_monthly_markdown_report(
    report_month: str,
    metrics: Mapping[str, int] | None = None,
    generated_at: datetime | None = None,
) -> str:
    """Generate a compact monthly security report in Markdown."""
    metrics = metrics or {}
    generated = generated_at or datetime.now()

    metric_rows = "\n".join(f"| {key} | {value} |" for key, value in sorted(metrics.items()))
    if not metric_rows:
        metric_rows = "| No metrics supplied | 0 |"

    return f"""# Monthly Security Operations Report

> Project: {APP_TITLE}
> Report month: {report_month}
> Generated at: {generated:%Y-%m-%d %H:%M:%S}
> Mock data notice: {MOCK_DATA_WARNING}

## Summary Metrics

| Metric | Value |
|---|---:|
{metric_rows}

## Portfolio Scope

This report summarizes secure media inventory, export approvals, DLP/DRM Mock log review,
laptop and secure media export checks, and audit-ready evidence workflows.
"""
