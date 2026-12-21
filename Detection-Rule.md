
# Splunk Detection Rules

## DET-001: Failed Login Detection

### Detection Overview

| Parameter | Details |
|---|---|
| Alert Name | SOC - Failed Login Detection |
| SIEM | Splunk Enterprise |
| Index | phishing_lab |
| Log Source | soc_sample_logs_fixed.csv |
| Event Type | login_failure |
| Alert Type | Scheduled |
| Execution Frequency | Every 5 minutes |
| Trigger Condition | Number of results greater than 0 |
| Response Action | Shuffle SOAR Webhook |

## SPL Detection Query

```spl
index=phishing_lab source="soc_sample_logs_fixed.csv"
| rex field=_raw "^(?<timestamp>[^,]+),(?<lab_host>[^,]+),(?<lab_source>[^,]+),(?<event_type>[^,]+),(?<severity>[^,]+),(?<src_ip>[^,]+),(?<destination>[^,]+),(?<description>.*)$"
| search event_type="login_failure"
| table timestamp src_ip severity description
```

## Cron Schedule

```text
*/5 * * * *
```

## Detection Logic

1. Retrieve events from the phishing lab index.
2. Extract relevant fields from raw CSV logs.
3. Filter failed login events.
4. Extract the source IP and investigation context.
5. Trigger the configured Shuffle webhook.

## Sample Alert Payload

```json
{
  "search_name": "SOC - Failed Login Detection",
  "result": {
    "timestamp": "2026-12-04T10:18:00Z",
    "src_ip": "198.51.100.25",
    "severity": "medium",
    "description": "Simulated failed login attempt"
  }
}
```

## Automated Response

- IOC extraction
- VirusTotal reputation analysis
- AbuseIPDB threat intelligence enrichment
- Python risk classification
- Automated Jira incident creation
- Structured investigation report generation

## Detection Limitations

- The detection uses simulated failed login events.
- A failed login alone does not establish malicious activity.
- Repeated matching events may generate multiple Jira tickets.
- This rule demonstrates alert-driven SOC automation rather than direct phishing email detection.
- Real email investigations can also be submitted manually using structured JSON input.

## Validation Status

The Splunk alert and Shuffle webhook integration were successfully tested using simulated security events.
