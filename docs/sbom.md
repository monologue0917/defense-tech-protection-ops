# Software Bill of Materials

This document explains the SBOM artifact generated for the Defense-Tech
Protection Ops Center portfolio.

## Purpose

The SBOM is included to show dependency transparency for a job-ready security
operations portfolio. It does not make this repository a production compliance
system, but it demonstrates that third-party packages can be inventoried and
reviewed.

## Generated Artifact

```text
sbom/cyclonedx.json
```

The file is generated in CycloneDX JSON format by `cyclonedx-bom`.

Latest verified format:

```text
Format: CycloneDX
Spec version: 1.6
```

## Regenerate

From the repository root:

```powershell
python scripts/generate_dependency_reports.py
```

This also regenerates:

```text
docs/dependency_licenses.md
```

## Scope

The SBOM represents the Python validation environment used to run this
Streamlit portfolio. It includes runtime and development packages installed in
that environment.

It does not include:

- Node/npm packages
- Docker images
- real DLP/DRM/EDR/MDM/NAC tools
- Destiny ECM or any commercial security platform
- real company systems or real security logs

## Interview Talking Point

> I generated a CycloneDX SBOM to make the Python dependency set transparent.
> This supports the portfolio's security-quality story without adding heavy
> infrastructure or pretending to be a production compliance platform.
