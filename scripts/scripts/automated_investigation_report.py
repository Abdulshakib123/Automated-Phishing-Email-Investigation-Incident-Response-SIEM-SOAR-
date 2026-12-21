
"""
SOC Automated Investigation Report
Platform: Shuffle SOAR
Purpose: Generate structured investigation results
Author: Abdul Shakib
"""

import json
from datetime import datetime, timezone

report = {
    # Investigation details
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "investigation_type": "Automated SOC Phishing Investigation",

    # IOC and network intelligence
    "ip_address": "$risk_classification.message.ioc_ip",
    "domain": "$risk_classification.message.domain",
    "country": "$risk_classification.message.country",
    "isp": "$risk_classification.message.isp",
    "usage_type": "$risk_classification.message.usage_type",
    "asn": "$risk_classification.message.asn",
    "network": "$risk_classification.message.network",

    # VirusTotal intelligence
    "virustotal_malicious": "$risk_classification.message.virustotal_malicious",
    "virustotal_suspicious": "$risk_classification.message.virustotal_suspicious",
    "virustotal_harmless": "$risk_classification.message.virustotal_harmless",
    "virustotal_undetected": "$risk_classification.message.virustotal_undetected",

    # AbuseIPDB intelligence
    "abuse_confidence_score": "$risk_classification.message.abuse_confidence_score",
    "total_abuse_reports": "$risk_classification.message.total_abuse_reports",
    "last_reported_at": "$risk_classification.message.last_reported_at",

    # Risk classification and response
    "risk_level": "$risk_classification.message.risk_level",
    "jira_priority": "$risk_classification.message.jira_priority",
    "recommended_action": "$risk_classification.message.recommended_action",

    # Jira incident details
    "jira_ticket": "$jira_create_incident.body.key",
    "jira_http_status": "$jira_create_incident.status",

    # Investigation references
    "virustotal_link": "$risk_classification.message.virustotal_link",
    "abuseipdb_link": "$risk_classification.message.abuseipdb_link",

    # Automation platforms
    "siem_platform": "Splunk Enterprise",
    "soar_platform": "Shuffle SOAR",
    "incident_management": "Jira"
}

# Generate structured JSON report
print(json.dumps(report, indent=4))
