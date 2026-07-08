import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
findings = [
    [
        "LIN-001",
        "SSH Password Authentication Enabled",
        "High",
        "CIS 5.2",
        "Sample sshd_config allows password authentication for remote access."
    ],
    [
        "LIN-002",
        "Root SSH Login Not Explicitly Disabled",
        "High",
        "CIS 5.2",
        "PermitRootLogin is not set to no in the sample baseline."
    ],
    [
        "LIN-003",
        "Firewall Default Deny Missing",
        "Medium",
        "CIS 3.5",
        "UFW policy does not show default deny inbound rule."
    ],
    [
        "LIN-004",
        "Auditd Rules Incomplete",
        "Medium",
        "CIS 4.1",
        "Privileged command monitoring is partially configured."
    ],
    [
        "LIN-005",
        "Password Aging Policy Weak",
        "Medium",
        "CIS 5.4",
        "PASS_MAX_DAYS exceeds recommended enterprise baseline."
    ],
    [
        "LIN-006",
        "Unused Service Enabled",
        "Low",
        "CIS 2.2",
        "Sample service inventory includes avahi-daemon on a server profile."
    ]
]

output = []
output.append("# Linux Server Hardening Audit Findings Summary")
output.append("")
output.append(f"Total findings: {len(findings)}")
output.append("")
for fid, title, severity, mapping, evidence in findings:
    output.append(f"## {fid} - {title}")
    output.append("")
    output.append(f"- Severity: {severity}")
    output.append(f"- Mapping: {mapping}")
    output.append(f"- Evidence: {evidence}")
    output.append("")

data = [
    {"id": fid, "title": title, "severity": severity, "mapping": mapping, "evidence": evidence}
    for fid, title, severity, mapping, evidence in findings
]

(ROOT / "evidence").mkdir(exist_ok=True)
(ROOT / "evidence" / "linux-hardening-findings.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
(ROOT / "evidence" / "hardening-summary.md").write_text("\n".join(output) + "\n", encoding="utf-8")

print("Completed Linux Server Hardening Audit")
print(f"Findings: {len(findings)}")
print("Summary: evidence/hardening-summary.md")
