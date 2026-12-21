
# Email Phishing Investigation & Automated Incident Response

## Project Overview

This project demonstrates a SOC automation workflow designed to investigate suspicious email-related IP addresses, enrich indicators with threat intelligence, classify risks, generate incident tickets, and monitor investigation results through a centralized security dashboard.

The project simulates real-world SOC Level 1 investigation and incident response activities.

## Project Objectives

- Analyze suspicious email headers and extract indicators of compromise (IOCs).
- Perform automated IP reputation analysis.
- Integrate SIEM and SOAR platforms.
- Enrich incidents using external threat intelligence.
- Automate risk classification and Jira ticket creation.
- Generate structured investigation reports.
- Monitor security investigations through a centralized dashboard.
- Prevent duplicate investigation records during synchronization.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Gmail | Suspicious email collection |
| Thunderbird | Email header analysis |
| CyberChef | Data decoding and IOC analysis |
| Splunk Enterprise | SIEM, detection and monitoring |
| Shuffle SOAR | Security workflow automation |
| VirusTotal API v3 | IP reputation analysis |
| AbuseIPDB API v2 | IP abuse intelligence |
| Python | Risk classification and integration |
| Jira | Incident management |
| SQLite | Duplicate record prevention |
| Windows Task Scheduler | Background synchronization |
| PowerShell and DPAPI | Secure credential handling |
| HTTPS/TLS | Secure data transmission |

## Project Architecture


```mermaid
flowchart TD
    A["Suspicious Email - Gmail"] --> B["Manual Email Header Analysis"]
    B --> C["IOC Extraction"]
    C --> D["Manual JSON Input"]
    S["Splunk Enterprise - Scheduled Alert"] --> E["Shuffle SOAR Webhook"]
    D --> F["Shuffle IOC Extraction"]
    E --> F
    F --> G["VirusTotal API v3"]
    G --> H["AbuseIPDB API v2"]
    H --> I["Python Risk Classification"]
    I --> J["Jira Incident Creation"]
    J --> K["Automated Investigation Report"]
    K --> L["Local Python Integration"]
    L --> M["SQLite Duplicate Prevention"]
    M --> N["Splunk HEC - Secure HTTPS"]
    N --> O["SOC Monitoring Dashboard"]

    classDef input fill:#2563eb,color:#ffffff,stroke:#1d4ed8
    classDef automation fill:#ea580c,color:#ffffff,stroke:#c2410c
    classDef intelligence fill:#7c3aed,color:#ffffff,stroke:#6d28d9
    classDef response fill:#16a34a,color:#ffffff,stroke:#15803d
    classDef storage fill:#475569,color:#ffffff,stroke:#334155

    class A,B,C,D,S input
    class E,F,I,K,L automation
    class G,H intelligence
    class J,O response
    class M,N storage
```


## Automated Investigation Workflow

1. Receive a security alert or manually submitted investigation payload.
2. Extract the suspicious IP address.
3. Retrieve VirusTotal reputation statistics.
4. Retrieve AbuseIPDB threat intelligence.
5. Classify the risk using Python.
6. Generate an enriched Jira incident ticket.
7. Generate a structured investigation report.
8. Synchronize investigation results with Splunk.
9. Display investigation metrics through the SOC dashboard.

## Risk Classification Logic

| Risk Level | Classification Criteria |
|---|---|
| HIGH | Malicious vendors >= 5 OR AbuseIPDB score >= 75 |
| MEDIUM | Malicious vendors > 0 OR suspicious vendors > 0 OR AbuseIPDB score >= 25, when HIGH conditions are not met |
| LOW | Neither HIGH nor MEDIUM conditions are met |
| UNKNOWN | API investigation or classification failure |

These thresholds are custom project rules and are not universal industry standards.

## Advanced Threat Intelligence Enrichment

The automated Jira incident includes:

- Investigated IP address
- Associated domain
- Country code
- Internet Service Provider (ISP)
- Network usage type
- Autonomous System Number (ASN)
- Network range
- VirusTotal malicious vendor count
- VirusTotal suspicious vendor count
- VirusTotal harmless vendor count
- VirusTotal undetected vendor count
- AbuseIPDB confidence score
- Total abuse reports
- Last reported timestamp
- Risk classification
- Recommended response action
- Direct threat intelligence investigation links

Automatic Jira priority and incident labels are also configured.

## Incident Response Recommendations

| Risk | Recommended Action |
|---|---|
| HIGH | Escalate to SOC L2 and consider blocking after validation |
| MEDIUM | Perform further investigation and correlate security logs |
| LOW | Continue monitoring and close after analyst review |
| UNKNOWN | Investigate API or classification failures |

## SOC Monitoring Dashboard

The Splunk dashboard provides:

- Total investigations
- High-risk investigations
- Medium-risk investigations
- Low-risk investigations
- Risk distribution
- Investigation timeline
- Recent investigation records
- Jira ticket references

## Security Controls

- HTTPS communication with certificate validation
- Encrypted credential storage using Windows DPAPI
- Restricted credential directory permissions
- SQLite-based duplicate record prevention
- Local Splunk HEC integration
- Separation of test and investigation records
- No intentional public exposure of the local Splunk HEC endpoint

## Testing and Validation

| Validation | Result |
|---|---|
| Splunk webhook integration | Successful |
| IOC extraction | Successful |
| VirusTotal API integration | Successful |
| AbuseIPDB API integration | Successful |
| Risk classification | Successful |
| Automated Jira ticket creation | HTTP 201 |
| Advanced Jira enrichment | Verified |
| Secure Splunk HEC communication | Verified |
| Historical investigation records | 10 |
| Unique execution records | 10 |
| Duplicate records in validation dataset | 0 |
| Missing Jira ticket mappings | 0 |
| Latest scheduled background synchronization | Pending verification |

## Current Scope and Limitations

- Email header analysis and initial IOC extraction are performed manually.
- Automated risk classification currently focuses on IP reputation.
- An associated network domain is not necessarily the actual email sender domain.
- SPF, DKIM and DMARC results are not yet included in automated risk scoring.
- Automated URL and attachment analysis are future enhancements.
- SQLite duplicate prevention applies to the local synchronization process, not Jira ticket creation.
- The synchronization script currently retrieves a limited number of recent executions.

## Future Enhancements

- Automated email header parsing
- Gmail spam ingestion
- Sender domain reputation analysis
- URL and attachment hash investigation
- Combined email phishing risk scoring
- Jira incident deduplication
- Automated SOC L2 escalation
- Improved execution history synchronization

## Skills Demonstrated

- SOC Level 1 incident investigation
- Email phishing analysis
- SIEM and SOAR integration
- Threat intelligence enrichment
- Splunk SPL
- Python automation
- REST API integration
- Incident management
- Security dashboard development
- Secure credential management
- Incident response documentation

## Disclaimer

This project was developed for educational purposes and controlled cybersecurity investigations. Public threat intelligence indicators are used for reputation analysis. No unauthorized exploitation or active scanning is performed.

---

## Project Implementation Evidence

### SOC Security Monitoring Dashboard

![SOC Security Monitoring Dashboard](evidence/14-SOC-Monitoring-Dashboard.png)

### Shuffle SOAR Automation Workflow

![Shuffle SOAR Workflow](evidence/03-Shuffle-Workflow.png)

### Automated Jira Incident

![Jira Incident](evidence/09-Jira-Incident.png)

### Implementation and Validation Screenshots

| No. | Evidence | Screenshot |
|---|---|---|
| 01 | Splunk Detection | [View](evidence/01-Splunk-Detection.png) |
| 02 | Scheduled Alert | [View](evidence/02-Splunk-Scheduled-Alert.png) |
| 03 | Shuffle Workflow | [View](evidence/03-Shuffle-Workflow.png) |
| 04 | Workflow Execution | [View](evidence/04-Shuffle-Successful-Execution.png) |
| 05 | IOC Extraction | [View](evidence/05-IOC-Extraction.png) |
| 06 | VirusTotal Enrichment | [View](evidence/06-VirusTotal-Enrichment.png) |
| 07 | AbuseIPDB Enrichment | [View](evidence/07-AbuseIPDB-Enrichment.png) |
| 08 | Risk Classification | [View](evidence/08-Risk-Classification.png) |
| 09 | Jira Incident | [View](evidence/09-Jira-Incident.png) |
| 10 | Investigation Report | [View](evidence/10-Investigation-Report.png) |
| 11 | Secure HEC Connection | [View](evidence/11-Secure-HEC-Connection.png) |
| 12 | Python Synchronization | [View](evidence/12-Python-Synchronization.png) |
| 13 | Duplicate Prevention | [View](evidence/13-Duplicate-Prevention.png) |
| 14 | SOC Monitoring Dashboard | [View](evidence/14-SOC-Monitoring-Dashboard.png) |
| 15 | Email Header Analysis | [View](evidence/15-Email-Header-Analysis.png) |
| 16 | Task Scheduler Configuration | [View](evidence/16-Task-Scheduler.png) |

### Additional Project Documentation

- [Detection Rules](Detection-Rule.md)
- [Shuffle SOAR Workflow](Shuffle-Workflow.md)
- [Incident Investigation](Incident-Investigation.md)
- [Risk Classification](Risk-Classification.md)
- [Testing and Validation](Testing-and-Validation.md)
- [MITRE ATT&CK Mapping](MITRE-ATTACK-Mapping.md)
- [Automation Scripts and Setup](scripts/README.md)
- [Complete Evidence Directory](evidence/)

> Evidence represents laboratory implementation and historical validation. Task Scheduler configuration does not independently establish successful unattended execution.


## Author

**Abdul Shakib**

Aspiring SOC Analyst | Cybersecurity Enthusiast
