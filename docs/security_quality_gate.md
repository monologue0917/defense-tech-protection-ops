# Security Quality Gate

This project is a job-ready portfolio, not a production security system. The
quality gate is designed to prove disciplined development habits: code hygiene,
rule-test coverage, dependency transparency, secret hygiene, and Mock-data
governance.

## Gate Summary

| Tool | Gate type | Blocking? | What it proves in this portfolio | Command |
|---|---|---:|---|---|
| ruff | Code quality | Yes | Python files in `src`, `tests`, and `scripts` follow basic lint/import rules. | `python -m ruff check src tests scripts` |
| ruff format | Formatting consistency | Yes in pre-commit | Shared modules, tests, and scripts are consistently formatted. | `python -m ruff format --check src tests scripts` |
| pytest | Behavior tests | Yes | Core rule classifiers, data loaders, and report generation work as expected. | `python -m pytest -q` |
| bandit | Python security scan | Yes in `security_scan.py` | Local scripts and shared modules do not contain obvious insecure Python patterns. | `python scripts/security_scan.py` |
| detect-secrets | Secret hygiene | Yes in `security_scan.py` and pre-commit | Source/config files do not accidentally contain API keys, tokens, private keys, or other secrets. | `python scripts/security_scan.py --secrets-only` |
| pip-audit | Dependency advisory scan | Advisory | Third-party dependency risk is checked when the environment and network support it. | `python scripts/security_scan.py` |
| pip-licenses | License inventory | Advisory/report | Reviewers can inspect package licenses used in the current Python validation environment. | `python scripts/generate_dependency_reports.py` |
| cyclonedx-bom | SBOM generation | Advisory/report | The project can produce a CycloneDX SBOM for dependency transparency. | `python scripts/generate_dependency_reports.py` |
| pre-commit | Local guardrail | Advisory workflow | Developers can run the same local checks before committing. | `pre-commit run --all-files` |

## Blocking Checks

The following checks should pass before the project is considered ready for a
portfolio review:

```text
python -m compileall .
python scripts/validate_project.py
python scripts/smoke_check.py
python -m pytest -q
python -m ruff check src tests scripts
python scripts/security_scan.py
```

`security_scan.py` treats `bandit` and `detect-secrets` as blocking checks. If
either reports a real issue, the issue should be fixed or explicitly documented
before continuing.

## Advisory Checks

The following checks improve transparency but can depend on the current
environment:

```text
pip-audit
pip-licenses
cyclonedx-bom
```

`pip-audit` may require internet access and a normal virtual environment. It is
non-blocking in the scripts because dependency advisories and network failures
should be reviewed, not hidden, but they should not prevent a local Mock-data
demo from running.

`pip-licenses` and `cyclonedx-bom` generate portfolio evidence files:

```text
docs/dependency_licenses.md
sbom/cyclonedx.json
```

These files show dependency transparency. They are snapshots of the current
validation environment, not a claim that this is a production compliance system.

## Mock-Data Governance

The security quality gate supports the project's data-safety policy:

- no real company data
- no real defense data
- no real security logs
- no real credentials or API keys
- no real internal system names or logos

`detect-secrets` is intentionally scoped to project source/config files and not
to generated dependency folders or UI reference exports. This keeps the signal
focused on accidental secrets in the portfolio codebase.

## Interview Talking Point

> I did not just build a Streamlit demo. I added lightweight quality gates:
> linting, tests, security scanning, secret scanning, dependency licenses, and
> SBOM generation. These checks support the portfolio's core security message:
> Mock data only, controlled scope, and auditable development practices.
