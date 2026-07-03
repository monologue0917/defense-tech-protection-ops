from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from dtpoc.data.loader import load_control_evidence_matrix, load_dlp_logs, load_export_requests
from dtpoc.domain.rules import classify_control_status, classify_dlp_event, classify_export_request
from dtpoc.reports.builder import generate_monthly_markdown_report


def main() -> int:
    export_df = load_export_requests()
    dlp_df = load_dlp_logs()
    control_df = load_control_evidence_matrix()

    if export_df.empty or dlp_df.empty or control_df.empty:
        print("Smoke check failed: Mock data did not load.")
        return 1

    export_result = classify_export_request(export_df.iloc[0])
    dlp_result = classify_dlp_event(dlp_df.iloc[0])
    control_result = classify_control_status(control_df.iloc[0])
    report = generate_monthly_markdown_report(
        "2026-07",
        {
            "exports": len(export_df),
            "dlp_events": len(dlp_df),
        },
    )

    if not isinstance(report, str) or "Defense-Tech Protection Ops Center" not in report:
        print("Smoke check failed: report generation returned unexpected output.")
        return 1

    print("Smoke check passed.")
    print(f"Sample export classification: {export_result}")
    print(f"Sample DLP classification: {dlp_result}")
    print(f"Sample control status: {control_result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
