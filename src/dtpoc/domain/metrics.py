"""Small, defensive metric helpers for pandas DataFrames."""

from __future__ import annotations

import pandas as pd


def safe_count(df: pd.DataFrame) -> int:
    return 0 if df.empty else int(len(df))


def count_eq(df: pd.DataFrame, column: str, value: object) -> int:
    if df.empty or column not in df.columns:
        return 0
    return int((df[column].fillna("").astype(str) == str(value)).sum())


def count_in(
    df: pd.DataFrame, column: str, values: list[object] | tuple[object, ...] | set[object]
) -> int:
    if df.empty or column not in df.columns:
        return 0
    normalized = {str(value) for value in values}
    return int(df[column].fillna("").astype(str).isin(normalized).sum())


def count_blank(df: pd.DataFrame, column: str) -> int:
    if df.empty or column not in df.columns:
        return 0
    series = df[column]
    return int((series.isna() | (series.astype(str).str.strip() == "")).sum())


def count_controls_by_status(df: pd.DataFrame) -> dict[str, int]:
    if df.empty or "current_status" not in df.columns:
        return {}
    counts = df["current_status"].fillna("UNKNOWN").astype(str).value_counts()
    return {str(status): int(count) for status, count in counts.items()}


def count_controls_by_risk(df: pd.DataFrame) -> dict[str, int]:
    if df.empty or "risk_level" not in df.columns:
        return {}
    counts = df["risk_level"].fillna("UNKNOWN").astype(str).value_counts()
    return {str(risk): int(count) for risk, count in counts.items()}
