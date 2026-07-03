"""Validation helpers for Mock CSV files."""

from __future__ import annotations

import pandas as pd

from dtpoc.data.loader import load_csv
from dtpoc.data.schemas import MOCK_FILE_SCHEMAS, MOCK_FILE_VALUE_RULES


def validate_required_columns(df: pd.DataFrame, required_columns: list[str]) -> list[str]:
    """Return required columns missing from a DataFrame."""
    return [column for column in required_columns if column not in df.columns]


def validate_allowed_values(
    df: pd.DataFrame,
    column: str,
    allowed_values: list[str],
) -> list[str]:
    """Return non-empty values outside a configured allowlist."""
    if df.empty or column not in df.columns:
        return []

    allowed = {str(value) for value in allowed_values}
    values = df[column].fillna("").astype(str).str.strip()
    invalid = sorted({value for value in values if value and value not in allowed})
    return invalid


def validate_all_mock_files() -> dict[str, list[str]]:
    """Validate all registered Mock CSV files and return missing columns by filename."""
    results: dict[str, list[str]] = {}
    for filename, required_columns in MOCK_FILE_SCHEMAS.items():
        df = load_csv(filename)
        results[filename] = validate_required_columns(df, required_columns)
    return results


def validate_all_mock_file_values() -> dict[str, list[str]]:
    """Validate configured Mock CSV value allowlists and return errors by filename."""
    results: dict[str, list[str]] = {}
    for filename, rules in MOCK_FILE_VALUE_RULES.items():
        df = load_csv(filename)
        errors: list[str] = []
        for column, allowed_values in rules.items():
            invalid_values = validate_allowed_values(df, column, allowed_values)
            if invalid_values:
                errors.append(f"{column}: {', '.join(invalid_values)}")
        results[filename] = errors
    return results
