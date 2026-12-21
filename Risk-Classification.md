
# Automated Risk Classification

## Overview

The risk classification engine uses Python to evaluate IP reputation intelligence collected from VirusTotal and AbuseIPDB.

The calculated risk determines incident prioritization and recommended response actions.

## Risk Classification Parameters

| Parameter | Data Source | Purpose |
|---|---|---|
| Malicious Vendors | VirusTotal | Identifies malicious reputation verdicts |
| Suspicious Vendors | VirusTotal | Identifies suspicious reputation verdicts |
| Abuse Confidence Score | AbuseIPDB | Measures confidence in reported IP abuse |

## Risk Classification Thresholds

| Risk Level | Conditions |
|---|---|
| HIGH | Malicious vendors >= 5 OR abuse confidence score >= 75 |
| MEDIUM | Malicious vendors > 0 OR suspicious vendors > 0 OR abuse confidence score >= 25, provided HIGH conditions are not met |
| LOW | Neither HIGH nor MEDIUM conditions are met |
| UNKNOWN | API investigation or classification failure |

These thresholds are custom rules developed for this SOC lab project.

## Python Classification Logic

```python
if malicious >= 5 or abuse_score >= 75:
    risk = "HIGH"

elif malicious > 0 or suspicious > 0 or abuse_score >= 25:
    risk = "MEDIUM"

else:
    risk = "LOW"
```

## Risk Decision Flow

```mermaid
flowchart TD
    A["Threat Intelligence Results"] --> B{"API Investigation Successful?"}
    B -->|No| C["UNKNOWN"]
    B -->|Yes| D{"Malicious >= 5 OR Abuse Score >= 75?"}
    D -->|Yes| E["HIGH RISK"]
    D -->|No| F{"Malicious > 0 OR Suspicious > 0 OR Abuse Score >= 25?"}
    F -->|Yes| G["MEDIUM RISK"]
    F -->|No| H["LOW RISK"]

    classDef high fill:#dc2626,color:#ffffff
    classDef medium fill:#ea580c,color:#ffffff
    classDef low fill:#16a34a,color:#ffffff
    classDef unknown fill:#64748b,color:#ffffff

    class E high
    class G medium
    class H low
    class C unknown
```

## Risk Classification Examples

The following examples demonstrate the expected behavior of the classification logic.

| Malicious Vendors | Suspicious Vendors | Abuse Score | Expected Risk |
|---:|---:|---:|---|
| 0 | 0 | 0 | LOW |
| 0 | 0 | 24 | LOW |
| 0 | 0 | 25 | MEDIUM |
| 1 | 0 | 0 | MEDIUM |
| 0 | 3 | 0 | MEDIUM |
| 4 | 0 | 74 | MEDIUM |
| 5 | 0 | 0 | HIGH |
| 0 | 0 | 75 | HIGH |
| 10 | 2 | 100 | HIGH |
| API Failure | N/A | N/A | UNKNOWN |

These examples represent expected logical outcomes, not independently verified live API executions.

## Incident Priority and Response

| Risk Level | Intended Jira Priority | Recommended Response |
|---|---|---|
| HIGH | High | Escalate to SOC L2 and consider containment after validation |
| MEDIUM | Medium | Perform further investigation and correlate security logs |
| LOW | Low | Continue monitoring and close after analyst review |
| UNKNOWN | Manual Review | Investigate API failures and missing intelligence |

## Additional Intelligence Fields

The following fields provide investigation context but do not directly influence the current risk calculation:

- Associated domain
- Country code
- Internet Service Provider
- Network usage type
- Autonomous System Number
- Network range
- Harmless vendor count
- Undetected vendor count
- Total abuse reports
- Last reported timestamp

## Initial Severity vs Calculated Risk

Initial severity is supplied by the incoming security alert.

Calculated risk is determined after threat intelligence enrichment.

The current classification engine does not directly use the initial severity value.

For example, an alert with HIGH initial severity may receive a LOW calculated risk when the reputation indicators do not meet the higher risk thresholds.

## Error Handling

API response statuses are evaluated before classification.

When the investigation fails, the classification code is designed to return UNKNOWN rather than incorrectly assigning LOW risk.

End-to-end failure handling requires further validation.

## Verified Investigation Example

| Parameter | Observed Result |
|---|---|
| Investigated IP | 8.8.8.8 |
| Malicious Vendors | 0 |
| Suspicious Vendors | 0 |
| Abuse Confidence Score | 0 |
| Calculated Risk | LOW |
| Jira Ticket | KAN-55 |
| Jira HTTP Status | 201 |

The LOW risk classification and enriched Jira description were successfully verified.

## Limitations

- IP reputation does not independently establish malicious activity.
- LOW risk does not guarantee that an IP or email is safe.
- Reputation data may change over time.
- The classification does not currently evaluate SPF, DKIM or DMARC.
- Sender domain, URL and attachment reputation are not included in risk scoring.
- Automatic Jira priority and failure handling require further validation.
- Recommended actions require human analyst review.

## Future Improvements

- Combined email phishing risk scoring
- Email authentication analysis
- Sender domain reputation scoring
- URL and attachment intelligence
- Alert severity correlation
- Context-aware risk assessment
- Automated escalation policies
- Improved error handling
