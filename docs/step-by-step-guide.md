# Step-by-Step Guide - Linux Server Hardening Audit

    ## Install Requirements

    This project requires Python 3 and Git. Optional tools are listed for real enterprise practice, but the safe lab evidence is fully local.

    ```bash
    python3 --version
    git --version
    ```

    Why: confirm the system can run the validation script and version the project.

    ## Run The Lab

    ```bash
    cd "/Users/davin/Documents/Labs and Tools/one-week-cybersecurity-projects/day-5-linux-server-hardening-audit"
    python3 scripts/audit_linux_hardening.py
    cat evidence/hardening-summary.md
    ```

    Why: the script reads safe local evidence and produces a repeatable finding summary.

    Expected output:

    ```text
    Completed Linux Server Hardening Audit
    Findings: 6
    ```

    ## Review Evidence

    ```bash
    ls evidence
    sed -n '1,160p' evidence/hardening-summary.md
    ```

    Why: evidence review proves the project is not just theory. It shows how findings are supported.

    ## Review Report

    ```bash
    sed -n '1,220p' reports/report.md
    open output/pdf/professional-report.pdf
    ```

    Why: a recruiter or hiring manager needs to see report quality, not only tool output.

    ## Screenshots To Take

    - 01-project-folder-structure.png - repository structure.
- 02-sshd-config-sample.png - sample SSH hardening evidence.
- 03-hardening-script-output.png - terminal showing audit score.
- 04-risk-matrix.png - risk assessment table in report.
- 05-portfolio-card.png - portfolio card after publishing.

    ## Safety Boundary

    Do not point these commands at a public company or real production system. This is a controlled local lab.
