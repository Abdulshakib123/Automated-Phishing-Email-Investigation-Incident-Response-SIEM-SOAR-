
# SOC Incident Investigation

## Investigation Overview

This document demonstrates practical SOC Level 1 investigation activities using email header analysis, IOC extraction, threat intelligence enrichment, automated risk classification and Jira incident management.

## Investigation Methodology

1. Identify a suspicious email or security alert.
2. Collect relevant investigation evidence.
3. Analyze email authentication headers.
4. Extract indicators of compromise.
5. Perform threat intelligence enrichment.
6. Evaluate the calculated risk.
7. Create an incident ticket.
8. Recommend appropriate response actions.
9. Document investigation findings.

---

## Case 01: Simulated Failed Login Investigation

| Parameter | Details |
|---|---|
| Incident ID | INC-001 |
| Incident Type | Failed Login |
| Data Source | Splunk Lab Logs |
| Source IP | 198.51.100.25 |
| Initial Severity | Medium |
| Investigation Method | Automated |
| Environment | Controlled SOC Lab |

### Investigation Process

- Splunk detected a simulated failed login event.
- The scheduled alert triggered the Shuffle webhook.
- Shuffle extracted the source IP address.
- VirusTotal and AbuseIPDB performed reputation checks.
- Python calculated the risk level.
- Jira incident creation and automated reporting were triggered.

### Analyst Findings

The investigated IP belongs to a reserved documentation address range. This scenario demonstrates the automation pipeline rather than a confirmed real-world attack.

### Recommended Action

Validate the alert context and review authentication logs before taking containment actions.

---

## Case 02: Public IP Reputation Investigation

| Parameter | Details |
|---|---|
| Incident ID | INC-002 |
| Incident Type | IP Reputation Analysis |
| Investigated IP | 8.8.8.8 |
| Investigation Method | Automated |
| Jira Ticket | KAN-55 |
| Jira HTTP Status | 201 |

### Network Intelligence

| Indicator | Observed Result |
|---|---|
| Associated Domain | google.com |
| Country | US |
| ISP | Google LLC |
| Usage Type | Content Delivery Network |
| ASN | 15169 |
| Network | 8.8.8.0/24 |

### VirusTotal Analysis

| Indicator | Result |
|---|---|
| Malicious Vendors | 0 |
| Suspicious Vendors | 0 |
| Harmless Vendors | 54 |
| Undetected Vendors | 38 |

### AbuseIPDB Analysis

| Indicator | Result |
|---|---|
| Abuse Confidence Score | 0% |
| Total Abuse Reports | 114 |
| Last Reported | 2026-12-18T02:53:34+00:00 |

### Risk Classification

**Calculated Risk: LOW**

The malicious vendor count, suspicious vendor count and abuse confidence score did not meet the HIGH or MEDIUM risk thresholds.

### Recommended Action

Continue monitoring and close the incident only after analyst review.

### Investigation Outcome

An enriched Jira ticket was successfully generated with network intelligence, reputation statistics, risk classification, recommended actions and investigation links.

The results represent a historical reputation snapshot and may change over time.

---

## Case 03: Real Email from Gmail Spam Folder

| Parameter | Details |
|---|---|
| Incident ID | INC-003 |
| Incident Type | Suspicious Email Investigation |
| Data Source | Gmail Spam Folder |
| Investigation Method | Manual Header Analysis and Automated IP Investigation |
| Sender Domain | sampark.gov.in |
| Sender Address | no-reply@sampark.gov.in |
| Public Mail Relay IP | 164.100.156.132 |
| Email Subject | Sajag Bharat / Vigilant India Magazine Circulation |

### Email Authentication Analysis

| Authentication Mechanism | Result |
|---|---|
| SPF | PASS |
| DKIM | PASS |
| DMARC | PASS |
| Transport Encryption | TLS 1.3 |
| Return-Path Alignment | Consistent with sender domain |

### Email Content Analysis

The email contained:

- Government magazine circulation content
- PDF download links
- Social media sharing links
- Unsubscribe functionality
- Email tracking functionality

### IOC Extraction

The public mail relay IP was extracted from the received email headers.

Private and loopback IP addresses were excluded from external reputation investigation.

### Investigation Payload

```json
{
  "search_name": "Real Email Phishing Investigation",
  "result": {
    "timestamp": "2026-12-18T18:32:10Z",
    "src_ip": "164.100.156.132",
    "severity": "medium",
    "description": "Suspicious email investigation from Gmail Spam folder",
    "sender_domain": "sampark.gov.in",
    "spf": "PASS",
    "dkim": "PASS",
    "dmarc": "PASS"
  }
}
```

### Analyst Assessment

The email appears consistent with a legitimate government newsletter based on the available header and content evidence.

However, successful authentication does not guarantee that an email is safe.

The presence of an email in the spam folder does not independently establish phishing activity.

### Recommended Action

- Review the sender identity and email context.
- Perform reputation analysis of the public mail relay IP.
- Validate embedded URLs independently.
- Avoid opening unverified links or attachments.
- Complete analyst review before closing the investigation.

### Investigation Status

Manual email header analysis and IOC extraction were completed.

A structured payload was prepared for automated IP investigation.

The final automated risk result and Jira ticket reference for this case are not documented as verified.

---

## Incident Response Matrix

| Risk Level | Analyst Response |
|---|---|
| HIGH | Escalate to SOC L2 and consider containment after validation |
| MEDIUM | Perform further investigation and correlate security logs |
| LOW | Continue monitoring and review before closure |
| UNKNOWN | Investigate missing intelligence or API failures |

## Investigation Limitations

- IP reputation alone cannot establish whether an email is phishing.
- Email authentication results require contextual analysis.
- Automated URL and attachment reputation analysis are not implemented.
- Current risk classification is based on IP threat intelligence.
- Recommended actions do not automatically block IP addresses.
- Public threat intelligence results require analyst validation.

## Evidence Handling

Personal recipient addresses, authentication credentials, private tokens and sensitive email identifiers are excluded from this documentation.

## Conclusion

The project demonstrates practical SOC investigation, threat intelligence enrichment, automated incident creation and analyst-oriented response recommendations through an integrated SIEM and SOAR environment.
