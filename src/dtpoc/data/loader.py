"""CSV loading helpers for Mock portfolio data."""

from __future__ import annotations

import pandas as pd

from dtpoc.config import DATA_DIR

DATETIME_LIKE_COLUMNS = {
    "issued_date",
    "due_date",
    "returned_date",
    "event_time",
    "requested_at",
    "exported_at",
    "export_date",
    "expected_return_date",
    "actual_return_date",
}


def load_csv(filename: str) -> pd.DataFrame:
    """Load a repository-local Mock CSV file."""
    path = DATA_DIR / filename
    if not path.exists():
        return pd.DataFrame()

    df = pd.read_csv(path)
    for column in df.columns:
        if column in DATETIME_LIKE_COLUMNS or column.endswith("_date") or column.endswith("_at"):
            df[column] = pd.to_datetime(df[column], errors="coerce")
    return df


def load_media_inventory() -> pd.DataFrame:
    return load_csv("mock_media_inventory.csv")


def load_export_requests() -> pd.DataFrame:
    return load_csv("mock_export_requests.csv")


def load_dlp_logs() -> pd.DataFrame:
    return load_csv("mock_dlp_logs.csv")


def load_drm_logs() -> pd.DataFrame:
    return load_csv("mock_drm_logs.csv")


def load_laptop_export() -> pd.DataFrame:
    return load_csv("mock_laptop_export.csv")


def load_control_evidence_matrix() -> pd.DataFrame:
    return load_csv("mock_control_evidence_matrix.csv")
