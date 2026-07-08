# Linux Server Hardening Audit Findings Summary

Total findings: 6

## LIN-001 - SSH Password Authentication Enabled

- Severity: High
- Mapping: CIS 5.2
- Evidence: Sample sshd_config allows password authentication for remote access.

## LIN-002 - Root SSH Login Not Explicitly Disabled

- Severity: High
- Mapping: CIS 5.2
- Evidence: PermitRootLogin is not set to no in the sample baseline.

## LIN-003 - Firewall Default Deny Missing

- Severity: Medium
- Mapping: CIS 3.5
- Evidence: UFW policy does not show default deny inbound rule.

## LIN-004 - Auditd Rules Incomplete

- Severity: Medium
- Mapping: CIS 4.1
- Evidence: Privileged command monitoring is partially configured.

## LIN-005 - Password Aging Policy Weak

- Severity: Medium
- Mapping: CIS 5.4
- Evidence: PASS_MAX_DAYS exceeds recommended enterprise baseline.

## LIN-006 - Unused Service Enabled

- Severity: Low
- Mapping: CIS 2.2
- Evidence: Sample service inventory includes avahi-daemon on a server profile.

