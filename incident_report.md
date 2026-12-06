# Example SOC Triage Report

## Case details
- **Case ID:** LAB-001
- **Environment:** Synthetic Windows-style event dataset
- **Status:** Training exercise
- **Evidence source:** `sample_logs/windows_security_events.csv`

## Observation
The sample data contains four failed logon events (Event ID 4625) for the account `administrator` from source IP `198.51.100.23`, followed by one successful logon (Event ID 4624).

## Initial assessment
This pattern is suspicious and could be consistent with repeated password guessing followed by a successful authentication. However, the CSV alone does not establish who operated the source IP, whether the login was authorized, or whether the account was compromised.

The addresses in this dataset are reserved for documentation and examples; they do not identify real public hosts.

## Recommended analyst actions
1. Confirm whether the administrator login was expected and authorized.
2. Review the full authentication logs around the observed timestamps.
3. Check endpoint telemetry for activity after the successful logon.
4. Review account changes and privileged actions.
5. If this were a real environment and compromise were confirmed, follow the organization's escalation and containment procedures.

## Conclusion
The synthetic events demonstrate a pattern worth triaging. More evidence is required before classifying it as a confirmed incident.

## MITRE ATT&CK note
Repeated password attempts may be relevant to **Brute Force (T1110)**, but technique mapping should be treated as a hypothesis until supported by sufficient evidence.

## Limitations
- The dataset is small and synthetic.
- No endpoint process, network, or identity-provider telemetry is included.
- The analysis script only counts failed logons; it does not prove malicious intent.
