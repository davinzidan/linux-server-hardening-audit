# Professional Security Report - Linux Server Hardening Audit

    ## Executive Summary

    Enterprise-style Linux hardening audit for a fictional healthcare client using sample Ubuntu configuration files, CIS-style checks, risk scoring, and remediation evidence.

    The assessment identified control gaps that would matter in a real enterprise review. All testing was performed against local, simulated evidence.

    ## Methodology

    1. Confirm legal and ethical lab scope.
    2. Build sample evidence files.
    3. Run local analysis script.
    4. Review generated findings.
    5. Map findings to security frameworks.
    6. Prioritize remediation by business risk.
    7. Package evidence for GitHub, portfolio, and interview discussion.

    ## Findings

    | ID | Finding | Severity | Mapping | Evidence |
| --- | --- | --- | --- | --- |
| LIN-001 | SSH Password Authentication Enabled | High | CIS 5.2 | Sample sshd_config allows password authentication for remote access. |
| LIN-002 | Root SSH Login Not Explicitly Disabled | High | CIS 5.2 | PermitRootLogin is not set to no in the sample baseline. |
| LIN-003 | Firewall Default Deny Missing | Medium | CIS 3.5 | UFW policy does not show default deny inbound rule. |
| LIN-004 | Auditd Rules Incomplete | Medium | CIS 4.1 | Privileged command monitoring is partially configured. |
| LIN-005 | Password Aging Policy Weak | Medium | CIS 5.4 | PASS_MAX_DAYS exceeds recommended enterprise baseline. |
| LIN-006 | Unused Service Enabled | Low | CIS 2.2 | Sample service inventory includes avahi-daemon on a server profile. |

    ## Risk Assessment

    High findings should be remediated first because they can lead to unauthorized access, sensitive data exposure, privilege abuse, or loss of visibility. Medium findings reduce resilience and should be addressed in the next hardening cycle. Low findings are hygiene improvements.

    ## Recommendations

    - Enforce least privilege and secure defaults.
    - Add automated validation checks to CI.
    - Document ownership for every control.
    - Retest after remediation.
    - Keep evidence, screenshots, and reports organized for audit readiness.

    ## MITRE ATT&CK Mapping

    - T1021.004: Remote Services: SSH
- T1078: Valid Accounts
- T1548.003: Sudo and Sudo Caching
- T1562.001: Impair Defenses

    ## OWASP / CIS / Cloud Mapping

    Primary mapping: Lynis-style audit, CIS controls, UFW, auditd, SSH hardening, Bash/Python

    ## CVE References

    - No vulnerable package exploitation was performed.
- References include CIS Ubuntu Linux Benchmark concepts and Ubuntu security documentation.

    ## References

    - OWASP documentation and testing guides.
    - MITRE ATT&CK knowledge base.
    - CIS benchmark concepts.
    - Vendor security best-practice documentation.
