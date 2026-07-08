# Risk Assessment

| ID | Finding | Severity | Mapping | Evidence |
| --- | --- | --- | --- | --- |
| LIN-001 | SSH Password Authentication Enabled | High | CIS 5.2 | Sample sshd_config allows password authentication for remote access. |
| LIN-002 | Root SSH Login Not Explicitly Disabled | High | CIS 5.2 | PermitRootLogin is not set to no in the sample baseline. |
| LIN-003 | Firewall Default Deny Missing | Medium | CIS 3.5 | UFW policy does not show default deny inbound rule. |
| LIN-004 | Auditd Rules Incomplete | Medium | CIS 4.1 | Privileged command monitoring is partially configured. |
| LIN-005 | Password Aging Policy Weak | Medium | CIS 5.4 | PASS_MAX_DAYS exceeds recommended enterprise baseline. |
| LIN-006 | Unused Service Enabled | Low | CIS 2.2 | Sample service inventory includes avahi-daemon on a server profile. |
