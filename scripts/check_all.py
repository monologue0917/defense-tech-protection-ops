from __future__ import annotations

import subprocess  # nosec B404
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass
class CheckResult:
    name: str
    returncode: int
    critical: bool


def print_header(title: str) -> None:
    print()
    print("=" * 72)
    print(title)
    print("=" * 72)


def run_command(name: str, command: list[str], *, critical: bool = True) -> CheckResult:
    print_header(name)
    print(" ".join(command))
    completed = subprocess.run(command, cwd=ROOT)  # nosec B603
    result = CheckResult(name=name, returncode=completed.returncode, critical=critical)
    if completed.returncode != 0:
        label = "CRITICAL" if critical else "OPTIONAL"
        print(f"{label} check failed: {name} (exit {completed.returncode})")
    else:
        print(f"Passed: {name}")
    return result


def main() -> int:
    checks = [
        (
            "compileall",
            [sys.executable, "-m", "compileall", "."],
        ),
        (
            "project validator",
            [sys.executable, "scripts/validate_project.py"],
        ),
        (
            "smoke check",
            [sys.executable, "scripts/smoke_check.py"],
        ),
        (
            "pytest",
            [sys.executable, "-m", "pytest", "-q"],
        ),
        (
            "ruff",
            [sys.executable, "-m", "ruff", "check", "src", "tests", "scripts"],
        ),
        (
            "ruff format",
            [sys.executable, "-m", "ruff", "format", "--check", "src", "tests", "scripts"],
        ),
    ]

    results: list[CheckResult] = []
    for name, command in checks:
        result = run_command(name, command)
        results.append(result)
        if result.returncode != 0:
            print()
            print("Stopping because a critical check failed.")
            return result.returncode

    optional_checks = [
        (
            "security scan",
            [sys.executable, "scripts/security_scan.py"],
        ),
        (
            "dependency reports",
            [sys.executable, "scripts/generate_dependency_reports.py"],
        ),
    ]
    for name, command in optional_checks:
        results.append(run_command(name, command, critical=False))

    print_header("Final summary")
    critical_failed = [r for r in results if r.critical and r.returncode != 0]
    optional_failed = [r for r in results if not r.critical and r.returncode != 0]

    if critical_failed:
        for result in critical_failed:
            print(f"FAILED: {result.name}")
        return 1

    print("Critical checks passed.")
    if optional_failed:
        print("Optional checks reported issues:")
        for result in optional_failed:
            print(f"- {result.name} exited with {result.returncode}")
    else:
        print("Optional checks passed or were skipped.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
