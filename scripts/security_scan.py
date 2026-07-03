from __future__ import annotations

import argparse
import importlib.util
import json
import os
import subprocess  # nosec B404
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SECRET_SCAN_PATHS = [
    "src",
    "scripts",
    "tests",
    "pages",
    "app.py",
    "sitecustomize.py",
    "README.md",
    "requirements.txt",
    "requirements-dev.txt",
    "pyproject.toml",
    ".pre-commit-config.yaml",
]


@dataclass
class ScanResult:
    name: str
    status: str
    blocking: bool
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


def run_bandit() -> ScanResult:
    print_header("bandit")
    if not module_available("bandit"):
        message = "Skipped: bandit is not installed. Run pip install -r requirements-dev.txt."
        print(message)
        return ScanResult("bandit", "skipped", blocking=True, details=message)

    command = [sys.executable, "-m", "bandit", "-q", "-r", "src", "scripts"]
    print(" ".join(command))
    completed = run_subprocess(command)
    if completed.returncode == 0:
        return ScanResult("bandit", "passed", blocking=True, details="No bandit findings.")
    return ScanResult(
        "bandit", "failed", blocking=True, details=f"Exit code {completed.returncode}."
    )


def run_pip_audit() -> ScanResult:
    print_header("pip-audit")
    if not module_available("pip_audit"):
        message = "Skipped: pip-audit is not installed. Run pip install -r requirements-dev.txt."
        print(message)
        return ScanResult("pip-audit", "skipped", blocking=False, details=message)
    if not module_available("venv"):
        message = "Skipped: this Python runtime does not provide the venv module."
        print(message)
        return ScanResult("pip-audit", "skipped", blocking=False, details=message)

    command = [
        sys.executable,
        "-m",
        "pip_audit",
        "--skip-editable",
        "--vulnerability-service",
        "osv",
    ]
    print(" ".join(command))
    completed = run_subprocess(command)
    if completed.returncode == 0:
        return ScanResult("pip-audit", "passed", blocking=False, details="No advisories reported.")

    details = (
        "pip-audit reported advisories or could not reach the audit service. "
        f"Exit code {completed.returncode}."
    )
    return ScanResult("pip-audit", "failed", blocking=False, details=details)


def count_detected_secrets(scan_output: str) -> tuple[int, str]:
    try:
        payload = json.loads(scan_output)
    except json.JSONDecodeError:
        return 1, "detect-secrets returned non-JSON output."

    results = payload.get("results", {})
    if not isinstance(results, dict):
        return 1, "detect-secrets returned an unexpected results shape."

    finding_count = 0
    files: list[str] = []
    for filename, findings in results.items():
        if isinstance(findings, list) and findings:
            finding_count += len(findings)
            files.append(str(filename))

    if finding_count:
        return finding_count, f"Potential secrets found in: {', '.join(files)}"
    return 0, "No potential secrets found."


def run_detect_secrets() -> ScanResult:
    print_header("detect-secrets")
    if not module_available("detect_secrets"):
        message = (
            "Skipped: detect-secrets is not installed. Run pip install -r requirements-dev.txt."
        )
        print(message)
        return ScanResult("detect-secrets", "skipped", blocking=True, details=message)

    command = [
        sys.executable,
        "-m",
        "detect_secrets",
        "scan",
        "--all-files",
        *SECRET_SCAN_PATHS,
    ]
    print(" ".join(command))
    completed = run_subprocess(command, capture=True)
    if completed.returncode != 0:
        if completed.stdout:
            print(completed.stdout)
        if completed.stderr:
            print(completed.stderr)
        return ScanResult(
            "detect-secrets",
            "failed",
            blocking=True,
            details=f"Scan failed with exit code {completed.returncode}.",
        )

    finding_count, details = count_detected_secrets(completed.stdout)
    print(details)
    if finding_count:
        return ScanResult("detect-secrets", "failed", blocking=True, details=details)
    return ScanResult("detect-secrets", "passed", blocking=True, details=details)


def print_summary(results: list[ScanResult]) -> int:
    print_header("security scan summary")
    for result in results:
        gate = "blocking" if result.blocking else "advisory"
        print(f"{result.name}: {result.status} ({gate}) - {result.details}")

    blocking_failures = [result for result in results if result.blocking and result.failed]
    if blocking_failures:
        print("Security scan failed because a blocking check failed.")
        return 1

    advisory_failures = [result for result in results if not result.blocking and result.failed]
    if advisory_failures:
        print("Blocking checks passed. Advisory checks reported issues.")
        return 0

    print("Security scan passed. Advisory checks passed or were skipped.")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run lightweight security quality checks.")
    parser.add_argument(
        "--secrets-only",
        action="store_true",
        help="Run only detect-secrets. Intended for pre-commit.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.secrets_only:
        return print_summary([run_detect_secrets()])

    results = [
        run_bandit(),
        run_pip_audit(),
        run_detect_secrets(),
    ]
    return print_summary(results)


if __name__ == "__main__":
    raise SystemExit(main())
