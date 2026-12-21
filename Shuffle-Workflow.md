
# Shuffle SOAR Workflow Documentation

## Workflow Overview

**Workflow Name:** Email Phishing Investigation - SOC

This workflow automates IP-based threat intelligence enrichment, risk classification, incident creation and investigation reporting.

## Workflow Architecture

```mermaid
flowchart TD
    A["Splunk Webhook or Manual Input"] --> B["IOC Extraction"]
    B --> C["VirusTotal v3"]
    C --> D["HTTP 1 - AbuseIPDB"]
    D --> E["Risk Classification"]
    E --> F["Jira Create Incident"]
    F --> G["Automated Investigation Report"]
```

## Workflow Components

| Node | Technology | Function |
|---|---|---|
| Splunk Phishing Alert | Webhook | Receives security alert payloads |
| IOC Extraction | Python | Extracts IP and investigation context |
| VirusTotal v3 | REST API | Retrieves IP reputation statistics |
| HTTP 1 | AbuseIPDB API v2 | Retrieves abuse and network intelligence |
| Risk Classification | Python | Calculates risk and response recommendations |
| Jira Create Incident | HTTP POST | Creates enriched incident tickets |
| Automated Investigation Report | Python | Generates structured investigation results |

## 1. Webhook Trigger

Receives structured JSON payloads from Splunk scheduled alerts.

The workflow also supports manually submitted JSON payloads for controlled investigations.

## 2. IOC Extraction

Extracts the following information:

- Source IP address
- Event timestamp
- Initial severity
- Event description

The extracted IP address is forwarded to the threat intelligence services.

## 3. VirusTotal Integration

**API Version:** v3

**Method:** GET

**Endpoint:**

```text
https://www.virustotal.com/api/v3/ip_addresses/{ip_address}
```

### Extracted Intelligence

- Malicious vendor count
- Suspicious vendor count
- Harmless vendor count
- Undetected vendor count
- Autonomous System Number
- Network range

## 4. AbuseIPDB Integration

**API Version:** v2

**Method:** GET

**Endpoint:**

```text
https://api.abuseipdb.com/api/v2/check
```

### Extracted Intelligence

- Abuse confidence score
- Associated domain
- Country code
- Internet Service Provider
- Network usage type
- Total abuse reports
- Last reported timestamp

## 5. Risk Classification

The Python classification node combines VirusTotal and AbuseIPDB results.

| Risk | Criteria |
|---|---|
| HIGH | Malicious vendors >= 5 OR abuse score >= 75 |
| MEDIUM | Malicious vendors > 0 OR suspicious vendors > 0 OR abuse score >= 25, when HIGH conditions are not met |
| LOW | Neither HIGH nor MEDIUM conditions are met |
| UNKNOWN | API or classification failure |

The node also generates recommended actions, Jira priority values and direct investigation links.

Initial alert severity does not directly influence the calculated risk.

## 6. Jira Incident Creation

**Method:** POST

**Endpoint:**

```text
https://<jira-instance>/rest/api/2/issue
```

**Issue Type:** Task

The automated incident contains:

- Incident overview
- IOC and network intelligence
- VirusTotal intelligence
- AbuseIPDB intelligence
- Risk classification
- Recommended response action
- Investigation links
- Automation details

Dynamic priority and incident labels are configured.

Successful incident creation returns HTTP status 201.

## 7. Automated Investigation Report

The final Python node generates a structured JSON report containing:

- Investigation timestamp
- Investigated IP address
- Network intelligence
- Threat intelligence statistics
- Risk classification
- Recommended action
- Jira ticket reference
- Jira HTTP status
- Investigation links

The report is available through Shuffle execution history for local synchronization.

## 8. Splunk Dashboard Integration

A local Python script retrieves investigation reports through the Shuffle API.

The integration uses:

- Windows Task Scheduler
- Encrypted credentials using Windows DPAPI
- SQLite execution ID tracking
- HTTPS certificate validation
- Splunk HTTP Event Collector

The local integration transfers selected report fields to the Splunk investigation index.

## Validation Evidence

An advanced investigation was performed using the public IP address 8.8.8.8.

| Parameter | Observed Result |
|---|---|
| IP Address | 8.8.8.8 |
| Associated Domain | google.com |
| ISP | Google LLC |
| Country | US |
| ASN | 15169 |
| Network | 8.8.8.0/24 |
| Malicious Vendors | 0 |
| Suspicious Vendors | 0 |
| Harmless Vendors | 54 |
| Undetected Vendors | 38 |
| Abuse Confidence Score | 0 |
| Total Abuse Reports | 114 |
| Risk Classification | LOW |
| Jira Ticket | KAN-55 |
| Jira HTTP Status | 201 |

These results represent a historical investigation and may change over time.

## Security Considerations

- API credentials must never be committed to GitHub.
- Webhook secrets and authentication tokens must be removed from exported workflows.
- Local Splunk HEC is not intentionally exposed to the public internet.
- Threat intelligence results support analyst decisions but do not independently prove malicious activity.
- IP blocking requires additional analyst validation.

## Current Limitations

- Risk classification currently focuses on IP reputation.
- Full email header parsing and URL analysis are not automated.
- Jira ticket deduplication is not implemented.
- Automatic priority, labels and enriched report output require separate validation.
- Latest scheduled background synchronization remains pending verification.
- UNKNOWN risk handling requires further workflow-level validation.
