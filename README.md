# SOC Log Monitoring Lab

## Project overview
A beginner-friendly, offline Security Operations Center (SOC) lab that demonstrates how an analyst can review Windows-style security events, identify suspicious activity, and document an investigation.

**Important:** The events in this repository are synthetic examples created for learning. They are not logs from a real organization, and this project does not claim that a real attack occurred.

## Objectives
- Read and interpret sample authentication and account-management events
- Identify repeated failed logins and a successful login after failures
- Use a small Python script to summarize suspicious patterns
- Record findings, limitations, and recommended follow-up actions

## Repository contents
- `sample_logs/windows_security_events.csv` — synthetic Windows-style event records
- `analyze_logs.py` — Python script that summarizes failed logins by source IP
- `incident_report.md` — example investigation report based only on the sample data

## Requirements
- Python 3.8 or newer
- No third-party Python packages are required

## Run the analysis
From the repository folder, run:

```bash
python analyze_logs.py
```

The script reads the included CSV file and prints counts of failed logins grouped by source IP. It is a learning aid, not a production SIEM or an automated incident-response tool.

## Investigation workflow
1. Review the timestamps, event IDs, usernames, source IPs, and outcomes.
2. Look for repeated authentication failures.
3. Check whether a successful login follows the failures.
4. Validate the activity with endpoint, identity-provider, and network telemetry before drawing conclusions.
5. Document evidence, uncertainty, severity, and next steps.

## Learning outcomes
This lab practices basic log review, alert triage, evidence-based reporting, and clear communication—foundational skills for an entry-level SOC analyst.

## Further improvements
- Import real lab-generated Windows events from a controlled virtual machine.
- Add Sysmon telemetry and document the event sources.
- Build and test detection rules in a SIEM such as Wazuh.
- Map validated behaviors to relevant MITRE ATT&CK techniques.

## Disclaimer
For educational use only. Do not use the sample data to make claims about real users, systems, or incidents.
