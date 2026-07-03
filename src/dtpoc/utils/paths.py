"""Path helpers for repository-local files."""

from __future__ import annotations

from pathlib import Path


def get_project_root() -> Path:
    """Return the repository root directory."""
    return Path(__file__).resolve().parents[3]


def get_data_path(filename: str) -> Path:
    """Return an absolute path inside the data directory."""
    return get_project_root() / "data" / filename


def ensure_directory(path: str | Path) -> Path:
    """Create a directory if needed and return it as a Path."""
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory
