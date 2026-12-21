
# MITRE ATT&CK Mapping

## Overview

This document maps the SOC project's detection and investigation capabilities to relevant MITRE ATT&CK Enterprise tactics and techniques.

The objective is to demonstrate threat-informed detection, investigation and incident response capabilities.

## MITRE ATT&CK Technique Mapping

| Tactic | Technique ID | Technique Name | Coverage |
|---|---|---|---|
| Credential Access | T1110 | Brute Force | Partial |
| Credential Access | T1110.001 | Password Guessing | Partial |
| Initial Access | T1566 | Phishing | Partial |
| Initial Access | T1566.001 | Spearphishing Attachment | Not Implemented |
| Initial Access | T1566.002 | Spearphishing Link | Not Implemented |
| Initial Access | T1078 | Valid Accounts | Not Assessed |
| Command and Control | T1071.001 | Web Protocols | Not Assessed |

## 1. T1110 - Brute Force

**Tactic:** Credential Access

### Project Capability

- Failed login event detection using Splunk.
- Scheduled security alert execution.
- Source IP extraction.
- Automated threat intelligence enrichment.
- Jira incident creation.

### Detection Reference

DET-001: Failed Login Detection

### Coverage Status

Partial Coverage

The current detection identifies failed login events but does not independently confirm brute-force behavior.

A dedicated threshold-based correlation rule would improve detection coverage.

## 2. T1110.001 - Password Guessing

**Tactic:** Credential Access

### Project Capability

- Authentication failure monitoring.
- Source IP reputation investigation.
- Automated incident reporting.

### Coverage Status

Partial Coverage

The current rule provides relevant authentication telemetry but does not distinguish password guessing from legitimate authentication failures.

## 3. T1566 - Phishing

**Tactic:** Initial Access

### Project Capability

- Manual suspicious email investigation.
- Email header analysis using Thunderbird.
- SPF, DKIM and DMARC assessment.
- Public mail relay IP extraction.
- VirusTotal reputation analysis.
- AbuseIPDB threat intelligence enrichment.
- Automated risk classification.
- Jira incident documentation.

### Coverage Status

Partial Coverage

The project supports phishing investigation activities but does not automatically detect or confirm phishing emails.

## 4. T1566.001 - Spearphishing Attachment

**Tactic:** Initial Access

### Current Status

Not Implemented

Automated attachment extraction, file hash reputation analysis and malware sandbox integration are not currently implemented.

### Future Enhancement

- Attachment extraction
- SHA-256 hash calculation
- File reputation investigation
- Malware sandbox integration

## 5. T1566.002 - Spearphishing Link

**Tactic:** Initial Access

### Current Status

Not Implemented

The project supports manual identification of email links but does not currently perform automated malicious URL detection.

### Future Enhancement

- Automated URL extraction
- URL reputation analysis
- Domain reputation analysis
- Redirect chain investigation

## Detection and Investigation Coverage Matrix

| Security Capability | Implementation Status |
|---|---|
| Failed Login Detection | Implemented |
| Email Header Analysis | Manual |
| Email Authentication Analysis | Manual |
| IP Reputation Analysis | Automated |
| Threat Intelligence Enrichment | Automated |
| Risk Classification | Automated |
| Incident Ticket Creation | Automated |
| Investigation Reporting | Implemented |
| Historical Dashboard Monitoring | Verified |
| URL Reputation Analysis | Not Implemented |
| Attachment Analysis | Not Implemented |
| Automated IP Blocking | Not Implemented |

## SOC Response Workflow

```mermaid
flowchart TD
    A["Security Alert or Suspicious Email"] --> B["Detection and Investigation"]
    B --> C["IOC Extraction"]
    C --> D["Threat Intelligence Enrichment"]
    D --> E["Risk Classification"]
    E --> F["Jira Incident Creation"]
    F --> G["Analyst Review"]
    G --> H["Recommended Response"]
```

## Coverage Definitions

- Partial: Relevant detection or investigation capabilities exist, but complete technique-specific detection has not been demonstrated.
- Not Implemented: Required detection or investigation capabilities are not currently implemented.
- Not Assessed: The technique has not been evaluated within the project scope.

## Mapping Limitations

- MITRE ATT&CK mapping does not establish that an attack occurred.
- Failed login events alone do not confirm brute-force attacks.
- IP reputation alone does not confirm phishing activity.
- Threat intelligence enrichment is an investigation capability rather than an adversary technique.
- No complete technique coverage is claimed.
- The mappings represent project-specific analytical assessments, not official MITRE certification.

## Future Detection Improvements

- Threshold-based brute-force detection
- Authentication event correlation
- Password spraying detection
- Automated email ingestion
- Malicious URL detection
- Attachment reputation analysis
- Sender domain intelligence
- Context-aware phishing risk scoring

## References

- MITRE ATT&CK Enterprise:
  https://attack.mitre.org/

- T1110 - Brute Force:
  https://attack.mitre.org/techniques/T1110/

- T1110.001 - Password Guessing:
  https://attack.mitre.org/techniques/T1110/001/

- T1566 - Phishing:
  https://attack.mitre.org/techniques/T1566/

- T1566.001 - Spearphishing Attachment:
  https://attack.mitre.org/techniques/T1566/001/

- T1566.002 - Spearphishing Link:
  https://attack.mitre.org/techniques/T1566/002/

- T1078 - Valid Accounts:
  https://attack.mitre.org/techniques/T1078/

- T1071.001 - Web Protocols:
  https://attack.mitre.org/techniques/T1071/001/
