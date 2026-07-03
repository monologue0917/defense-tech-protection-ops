from __future__ import annotations

import pandas as pd

from dtpoc.data.loader import load_control_evidence_matrix
from dtpoc.data.schemas import (
    CONTROL_EVIDENCE_MATRIX_COLUMNS,
    CONTROL_EVIDENCE_RISK_VALUES,
    CONTROL_EVIDENCE_STATUS_VALUES,
)
from dtpoc.data.validators import validate_allowed_values, validate_required_columns


def test_control_evidence_matrix_required_columns_exist() -> None:
    df = load_control_evidence_matrix()
    assert validate_required_columns(df, CONTROL_EVIDENCE_MATRIX_COLUMNS) == []


def test_validate_allowed_values_reports_invalid_values() -> None:
    df = pd.DataFrame({"current_status": ["COVERED", "BAD_STATUS", ""]})

    assert validate_allowed_values(df, "current_status", CONTROL_EVIDENCE_STATUS_VALUES) == [
        "BAD_STATUS"
    ]


def test_control_evidence_matrix_value_allowlists() -> None:
    df = load_control_evidence_matrix()

    assert validate_allowed_values(df, "current_status", CONTROL_EVIDENCE_STATUS_VALUES) == []
    assert validate_allowed_values(df, "risk_level", CONTROL_EVIDENCE_RISK_VALUES) == []
