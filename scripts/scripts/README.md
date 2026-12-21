
# SOC Automation Scripts

## Overview

This directory contains Python, PowerShell and VBScript automation scripts developed for the Email Phishing Investigation and Automated Incident Response project.

The scripts support threat intelligence enrichment, risk classification, structured reporting, secure credential management and SIEM-SOAR integration.

## Script Inventory

| File | Purpose |
|---|---|
| risk_classification.py | Automated IP risk classification |
| automated_investigation_report.py | Structured JSON investigation reporting |
| shuffle_to_splunk.py | Shuffle execution retrieval and Splunk integration |
| run_soc.ps1 | Secure credential loading and Python execution |
| run_silent.vbs | Background automation execution |
| requirements.txt | Python dependency configuration |

## System Requirements

- Windows 10 or Windows 11
- Python 3
- Windows PowerShell
- Windows Task Scheduler
- Splunk Enterprise
- Shuffle SOAR account
- VirusTotal API access
- AbuseIPDB API access
- Jira account and API access

## Local Directory Structure

```text
C:\SOC_Automation\
    shuffle_to_splunk.py
    run_soc.ps1
    run_silent.vbs
    requirements.txt
    soc_ca.crt
    processed_executions.db
    credentials\
        shuffle_api.xml
        splunk_hec.xml
```

Credential files, local certificates and database files are not included in this repository.

## 1. Install Python Dependencies

Open PowerShell and execute:

```powershell
cd C:\SOC_Automation
python -m pip install -r requirements.txt
```

## 2. Configure Shuffle SOAR

Create the investigation workflow containing:

- Webhook trigger
- IOC extraction
- VirusTotal enrichment
- AbuseIPDB enrichment
- Risk classification
- Jira incident creation
- Automated investigation report

The risk classification and investigation report scripts are designed for the Shuffle Python execution environment.

They depend on Shuffle runtime variables and cannot be executed directly as standalone Python scripts.

## 3. Configure Splunk HEC

| Parameter | Configuration |
|---|---|
| Index | soc_investigations |
| Sourcetype | _json |
| Protocol | HTTPS |
| Port | 8088 |
| Endpoint | /services/collector/event |

Configure a valid HEC token and a trusted local TLS certificate.

The server certificate must match the configured hostname or IP address.

## 4. Configure Environment Variables

The integration script supports the following environment variables:

| Variable | Purpose |
|---|---|
| SHUFFLE_WORKFLOW_ID | Shuffle workflow identifier |
| SHUFFLE_API_KEY | Shuffle API authentication |
| SPLUNK_HEC_TOKEN | Splunk HEC authentication |

The repository uses placeholder configuration values.

Replace the workflow ID locally before execution.

Never commit actual credentials to GitHub.

## 5. Manual Execution

After configuring the workflow ID, credentials, certificate and Splunk HEC, execute:

```powershell
python shuffle_to_splunk.py
```

The script prompts for API credentials when the corresponding environment variables are unavailable.

## 6. Secure Credential Management

The local automation uses Windows Data Protection API (DPAPI) through PowerShell credential exports.

The PowerShell wrapper expects PSCredential-format XML files.

Credentials are loaded into temporary environment variables before Python execution.

The environment variables are removed from the wrapper process after execution.

Credential files must be created and accessed under the appropriate Windows user account and protected using restrictive file permissions.

## 7. Background Automation

Windows Task Scheduler is configured to execute the VBScript wrapper.

| Parameter | Value |
|---|---|
| Task Name | SOC Automated Investigation Sync |
| Program | wscript.exe |
| Arguments | C:\SOC_Automation\run_silent.vbs |
| Start In | C:\SOC_Automation |
| Repeat Interval | 5 minutes |
| Duration | Indefinitely |

The VBScript wrapper launches the PowerShell automation using a hidden window.

Final scheduled execution validation remains pending.

## 8. Duplicate Prevention

SQLite stores successfully processed Shuffle execution IDs.

Before sending an investigation to Splunk, the script checks whether its execution ID has already been processed.

Historical validation demonstrated:

- Total investigation records: 10
- Unique execution IDs: 10
- Duplicate records: 0

This mechanism reduces duplicate Splunk ingestion during repeated synchronization.

It does not prevent duplicate Jira tickets or guarantee exactly-once delivery under every failure condition.

## 9. Security Controls

- Environment-based API credential loading
- Windows DPAPI credential protection
- Restricted credential directory permissions
- HTTPS certificate verification
- Local SQLite execution tracking
- Local outbound API communication
- No intentional public exposure of Splunk HEC

## 10. Sensitive Files

The following files must not be uploaded to GitHub:

- API keys and authentication tokens
- Encrypted credential XML files
- TLS private keys
- Combined server PEM files containing private keys
- Local SQLite databases
- Unsanitized Shuffle workflow exports
- Raw email headers containing personal information
- Screenshots exposing credentials

## 11. Known Limitations

- The integration retrieves the latest 10 Shuffle executions.
- Execution pagination is not implemented.
- Advanced investigation fields are not all forwarded to Splunk.
- SQLite does not provide exactly-once delivery guarantees.
- Python error reporting and exit status handling require improvement.
- Latest scheduled background execution requires final validation.
- Repository scripts contain sanitized or adapted configuration values.
- Adapted repository scripts have not been independently tested end to end.

## 12. Future Improvements

- Execution pagination
- Improved retry mechanisms
- Structured application logging
- Failed execution recovery
- Enhanced duplicate prevention
- Automated email ingestion
- Advanced Splunk intelligence visualization
- Centralized secret management

## Disclaimer

These scripts were developed for educational cybersecurity laboratory purposes.

All investigations and automation activities must be performed within authorized environments.

## Author

Abdul Shakib

SOC Analyst Portfolio Project
