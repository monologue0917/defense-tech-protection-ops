from __future__ import annotations

import importlib.util
import os
import subprocess  # nosec B404
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
SBOM_DIR = ROOT / "sbom"
LICENSE_REPORT = DOCS_DIR / "dependency_licenses.md"
CYCLONEDX_REPORT = SBOM_DIR / "cyclonedx.json"


@dataclass
class ReportResult:
    name: str
    status: str
    path: Path | None
    details: str

    @property
    def failed(self) -> bool:
        return self.status == "failed"


def module_available(module_name: str) -> bool:
    return importlib.util.find_spec(module_name) is not None


def print_header(title: str) -> None:
    print()
    print("=" * 72)
    print(title)
    print("=" * 72)


def run_subprocess(
    command: list[str], *, capture: bool = False
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env.setdefault("PYTHONIOENCODING", "utf-8")
    return subprocess.run(  # nosec B603
        command,
        cwd=ROOT,
        env=env,
        text=True,
        capture_output=capture,
    )


def generate_license_report() -> ReportResult:
    print_header("dependency licenses")
    if not module_available("piplicenses"):
        message = "Skipped: pip-licenses is not installed. Run pip install -r requirements-dev.txt."
        print(message)
        return ReportResult("dependency licenses", "skipped", None, message)

    command = [
        sys.executable,
        "-m",
        "piplicenses",
        "--format",
        "markdown",
        "--with-urls",
        "--with-description",
    ]
    print(" ".join(command))
    completed = run_subprocess(command, capture=True)
    if completed.returncode != 0:
        if completed.stderr:
            print(completed.stderr)
        return ReportResult(
            "dependency licenses",
            "failed",
            None,
            f"pip-licenses exited with {completed.returncode}.",
        )

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    body = completed.stdout.strip()
    LICENSE_REPORT.write_text(
        (
            "# Dependency Licenses\n\n"
            f"Generated at: {generated_at}\n\n"
            "Scope: current Python validation environment for this Streamlit portfolio.\n\n"
            f"{body}\n"
        ),
        encoding="utf-8",
    )
    print(f"Wrote {LICENSE_REPORT}")
    return ReportResult(
        "dependency licenses", "passed", LICENSE_REPORT, "License report generated."
    )


def generate_cyclonedx_report() -> ReportResult:
    print_header("cyclonedx sbom")
    if not module_available("cyclonedx_py"):
        message = (
            "Skipped: cyclonedx-bom is not installed. Run pip install -r requirements-dev.txt."
        )
        print(message)
        return ReportResult("cyclonedx sbom", "skipped", None, message)

    SBOM_DIR.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable,
        "-m",
        "cyclonedx_py",
        "environment",
        "--pyproject",
        "pyproject.toml",
        "--output-reproducible",
        "--of",
        "JSON",
        "-o",
        str(CYCLONEDX_REPORT),
        sys.executable,
    ]
    print(" ".join(command))
    completed = run_subprocess(command, capture=True)
    if completed.stdout:
        print(completed.stdout)
    if completed.stderr:
        print(completed.stderr)

    if completed.returncode != 0:
        return ReportResult(
            "cyclonedx sbom",
            "failed",
            None,
            f"cyclonedx-bom exited with {completed.returncode}.",
        )

    print(f"Wrote {CYCLONEDX_REPORT}")
    return ReportResult("cyclonedx sbom", "passed", CYCLONEDX_REPORT, "SBOM generated.")


def print_summary(results: list[ReportResult]) -> int:
    print_header("dependency report summary")
    failed = [result for result in results if result.failed]
    for result in results:
        path = f" -> {result.path}" if result.path else ""
        print(f"{result.name}: {result.status}{path} - {result.details}")

    if failed:
        print("One or more dependency reports failed.")
        return 1

    print("Dependency reports generated or skipped with instructions.")
    return 0


def main() -> int:
    results = [
        generate_license_report(),
        generate_cyclonedx_report(),
    ]
    return print_summary(results)


if __name__ == "__main__":
    raise SystemExit(main())
