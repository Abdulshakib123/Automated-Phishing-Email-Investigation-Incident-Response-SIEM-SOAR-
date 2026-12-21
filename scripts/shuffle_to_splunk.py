
"""
SOC Automated Investigation Synchronization
Integration: Shuffle SOAR to Splunk Enterprise
Author: Abdul Shakib

Features:
- Shuffle REST API integration
- Secure HTTPS communication
- Environment-based credential loading
- SQLite duplicate prevention
- Automated investigation synchronization
"""

import requests
import json
import os
import getpass
import sqlite3

# Configuration
WORKFLOW_ID = os.getenv(
    "SHUFFLE_WORKFLOW_ID",
    "YOUR_WORKFLOW_ID"
)

SHUFFLE_URL = (
    f"https://shuffler.io/api/v1/workflows/"
    f"{WORKFLOW_ID}/executions?top=10"
)

HEC_URL = "https://127.0.0.1:8088/services/collector/event"

CA_CERT = r"C:\SOC_Automation\soc_ca.crt"

DB_PATH = r"C:\SOC_Automation\processed_executions.db"

# Secure credential loading
api_key = os.getenv("SHUFFLE_API_KEY")

if not api_key:
    api_key = getpass.getpass("Enter Shuffle API Key: ")

hec_token = os.getenv("SPLUNK_HEC_TOKEN")

if not hec_token:
    hec_token = getpass.getpass("Enter Splunk HEC Token: ")

headers = {
    "Authorization": f"Bearer {api_key}"
}

hec_headers = {
    "Authorization": f"Splunk {hec_token}",
    "Content-Type": "application/json"
}

try:
    # Initialize SQLite database
    with sqlite3.connect(DB_PATH) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS processed (
                execution_id TEXT PRIMARY KEY
            )
        """)
        db.commit()

    # Retrieve Shuffle execution history
    response = requests.get(
        SHUFFLE_URL,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()
    executions = response.json()

    print("Shuffle API Connected Successfully")
    print("Total Executions:", len(executions))

    for execution in executions:

        if execution.get("status") != "FINISHED":
            continue

        for node in execution.get("results", []):

            if node.get("action", {}).get("label") != "Automated_Investigation_Report":
                continue

            if node.get("status") != "SUCCESS":
                continue

            result = json.loads(node["result"])

            if not result.get("success"):
                continue

            data = result["message"]

            # Prepare Splunk investigation event
            event = {
                "src_ip": data["ip_address"],
                "malicious": int(data["virustotal_malicious"]),
                "suspicious": int(data["virustotal_suspicious"]),
                "abuse_score": int(data["abuse_confidence_score"]),
                "risk_level": data["risk_level"],
                "jira_ticket": data["jira_ticket"],
                "description": data["investigation_type"],
                "generated_at": data["generated_at"],
                "execution_id": execution["execution_id"],
                "test_event": False
            }

            # Check previously processed executions
            with sqlite3.connect(DB_PATH) as db:
                existing = db.execute(
                    "SELECT execution_id FROM processed "
                    "WHERE execution_id = ?",
                    (event["execution_id"],)
                ).fetchone()

            if existing:
                print(
                    "SKIPPED:",
                    event["jira_ticket"],
                    "- Already processed"
                )
                continue

            # Prepare Splunk HEC payload
            payload = {
                "index": "soc_investigations",
                "sourcetype": "_json",
                "event": event
            }

            # Send event through verified HTTPS
            hec_response = requests.post(
                HEC_URL,
                headers=hec_headers,
                json=payload,
                verify=CA_CERT,
                timeout=30
            )

            hec_response.raise_for_status()
            hec_result = hec_response.json()

            # Record successful synchronization
            if hec_result.get("code") == 0:

                with sqlite3.connect(DB_PATH) as db:
                    db.execute(
                        "INSERT OR IGNORE INTO processed "
                        "(execution_id) VALUES (?)",
                        (event["execution_id"],)
                    )
                    db.commit()

                print(
                    "SUCCESS:",
                    event["jira_ticket"],
                    "- Sent to Splunk"
                )

            else:
                print(
                    "FAILED:",
                    event["jira_ticket"],
                    hec_result
                )

except Exception as error:
    print("Error:", error)
