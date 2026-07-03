from __future__ import annotations

import pandas as pd

from dtpoc.domain.metrics import count_blank, count_eq, count_in, safe_count


def test_metric_helpers_handle_empty_frames() -> None:
    df = pd.DataFrame()

    assert safe_count(df) == 0
    assert count_eq(df, "status", "NORMAL") == 0
    assert count_in(df, "status", ["NORMAL"]) == 0
    assert count_blank(df, "approval_id") == 0


def test_metric_helpers_count_values_defensively() -> None:
    df = pd.DataFrame(
        {
            "status": ["NORMAL", "RISK", "NORMAL", None],
            "approval_id": ["APR-1", "", None, "   "],
        }
    )

    assert safe_count(df) == 4
    assert count_eq(df, "status", "NORMAL") == 2
    assert count_in(df, "status", ["NORMAL", "RISK"]) == 3
    assert count_blank(df, "approval_id") == 3
