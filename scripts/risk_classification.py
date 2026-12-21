
"""
SOC Automated Risk Classification
Platform: Shuffle SOAR
Intelligence Sources: VirusTotal v3 and AbuseIPDB v2
Author: Abdul Shakib
"""

import json


def safe_text(value):
    value = str(value).strip()

    if not value or value.lower() in ("none", "null"):
        return "Unknown"

    if value.startswith("$"):
        return "Unknown"

    return value


def safe_int(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


try:
    vt_status = int("$virustotal_v3_1.status")
    abuse_status = int("$http_1.status")

    if vt_status != 200 or abuse_status != 200:
        raise ValueError("API investigation failed")

    ip = "$ioc_extraction.message.ioc_ip"

    # VirusTotal intelligence
    malicious = int("$virustotal_v3_1.body.data.attributes.last_analysis_stats.malicious")
    suspicious = int("$virustotal_v3_1.body.data.attributes.last_analysis_stats.suspicious")
    harmless = safe_int("$virustotal_v3_1.body.data.attributes.last_analysis_stats.harmless")
    undetected = safe_int("$virustotal_v3_1.body.data.attributes.last_analysis_stats.undetected")

    asn = safe_text("$virustotal_v3_1.body.data.attributes.asn")
    network = safe_text("$virustotal_v3_1.body.data.attributes.network")

    # AbuseIPDB intelligence
    abuse_score = int("$http_1.body.data.abuseConfidenceScore")
    domain = safe_text("$http_1.body.data.domain")
    country = safe_text("$http_1.body.data.countryCode")
    isp = safe_text("$http_1.body.data.isp")
    usage_type = safe_text("$http_1.body.data.usageType")
    total_reports = safe_int("$http_1.body.data.totalReports")
    last_reported = safe_text("$http_1.body.data.lastReportedAt")

    # Risk classification
    if malicious >= 5 or abuse_score >= 75:
        risk = "HIGH"
        priority = "High"
        recommended_action = (
            "Escalate to SOC L2, investigate related activity "
            "and consider blocking the IP after validation."
        )

    elif malicious > 0 or suspicious > 0 or abuse_score >= 25:
        risk = "MEDIUM"
        priority = "Medium"
        recommended_action = (
            "Perform further investigation, correlate security "
            "logs and monitor suspicious activity."
        )

    else:
        risk = "LOW"
        priority = "Low"
        recommended_action = (
            "Continue monitoring. Close the incident only "
            "after analyst review."
        )

    # Structured investigation output
    result = {
        "ioc_ip": ip,
        "domain": domain,
        "country": country,
        "isp": isp,
        "usage_type": usage_type,
        "asn": asn,
        "network": network,
        "virustotal_malicious": malicious,
        "virustotal_suspicious": suspicious,
        "virustotal_harmless": harmless,
        "virustotal_undetected": undetected,
        "abuse_confidence_score": abuse_score,
        "total_abuse_reports": total_reports,
        "last_reported_at": last_reported,
        "risk_level": risk,
        "jira_priority": priority,
        "recommended_action": recommended_action,
        "virustotal_link": f"https://www.virustotal.com/gui/ip-address/{ip}",
        "abuseipdb_link": f"https://www.abuseipdb.com/check/{ip}"
    }

except Exception as e:
    result = {
        "risk_level": "UNKNOWN",
        "error": str(e)
    }

print(json.dumps(result, indent=4))
