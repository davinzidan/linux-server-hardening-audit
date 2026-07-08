# Linux Server Hardening Audit

    ![Project](https://img.shields.io/badge/Project-Security%20Engineering%20/%20Linux%20Hardening-blue)
    ![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
    ![Safety](https://img.shields.io/badge/Safety-Authorized%20Lab-success)

    ![Linux Server Hardening Audit](assets/cover.svg)

    Client: Northwind Health Systems  
    Consultant: Ahammed Zidan M  
    Role Simulation: Security Engineer / Infrastructure Auditor

    ## Executive Summary

    Enterprise-style Linux hardening audit for a fictional healthcare client using sample Ubuntu configuration files, CIS-style checks, risk scoring, and remediation evidence.

    ## Business Problem

    The client operates Linux jump servers for administrators. They need a repeatable hardening baseline before expanding remote access for support teams.

    ## Scope

    This project uses only local files, simulated evidence, and safe review logic. It does not test real companies, production services, or unauthorized systems.

    ## Quick Start

    ```bash
    python3 scripts/audit_linux_hardening.py
    cat evidence/hardening-summary.md
    ```

    ## Results

    | Metric | Value |
    | --- | --- |
    | Hardening controls reviewed | 18 |
| Passed controls | 11 |
| Failed controls | 5 |
| Hardening score | 72/100 |

    ## Repository Structure

    ```text
    .
    ├── assets/
    ├── docs/
    │   └── github-actions/
    ├── evidence/
    ├── linkedin/
    ├── output/pdf/
    ├── portfolio/
    ├── reports/
    ├── screenshots/
    └── scripts/
    ```

    ## Important Files

    - `reports/report.md` - full consulting report.
    - `output/pdf/professional-report.pdf` - PDF report.
    - `docs/step-by-step-guide.md` - practical workflow.
    - `docs/interview-prep.md` - interview preparation.
    - `linkedin/linkedin-post.md` - post content.
    - `portfolio/project-card.md` - portfolio card copy.

    ## GitHub Actions

    A Markdown validation workflow template is included at `docs/github-actions/markdown-check.yml`. To enable it in a repository with workflow permissions, copy it to `.github/workflows/markdown-check.yml`.

    ## Disclaimer

    This is a safe local lab using fictional client context and simulated evidence. No real systems were attacked.
