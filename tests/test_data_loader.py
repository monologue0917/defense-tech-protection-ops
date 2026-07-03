from __future__ import annotations

from dtpoc.config import DATA_DIR
from dtpoc.data.loader import load_control_evidence_matrix, load_csv
from dtpoc.data.schemas import MOCK_FILE_SCHEMAS
from dtpoc.data.validators import validate_required_columns


def test_mock_csv_files_exist() -> None:
    for filename in MOCK_FILE_SCHEMAS:
        assert (DATA_DIR / filename).exists(), filename


def test_required_columns_exist_for_each_mock_csv() -> None:
    for filename, required_columns in MOCK_FILE_SCHEMAS.items():
        df = load_csv(filename)
        assert not df.empty, filename
        assert validate_required_columns(df, required_columns) == []


def test_load_control_evidence_matrix_returns_dataframe() -> None:
    df = load_control_evidence_matrix()
    assert not df.empty
    assert (
        validate_required_columns(df, MOCK_FILE_SCHEMAS["mock_control_evidence_matrix.csv"]) == []
    )
