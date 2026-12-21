
# SOC Automated Investigation Synchronization
# Author: Abdul Shakib
# Purpose: Secure credential loading and Python execution
# Credential Protection: Windows DPAPI

$ErrorActionPreference = "Stop"

$BasePath = "C:\SOC_Automation"

$CredentialPath = Join-Path $BasePath "credentials"

$PythonScript = Join-Path $BasePath "shuffle_to_splunk.py"

try {

    # Load encrypted Shuffle credentials
    $ShuffleCredential = Import-Clixml (
        Join-Path $CredentialPath "shuffle_api.xml"
    )

    # Load encrypted Splunk HEC credentials
    $SplunkCredential = Import-Clixml (
        Join-Path $CredentialPath "splunk_hec.xml"
    )

    # Set temporary environment variables
    $env:SHUFFLE_API_KEY = (
        $ShuffleCredential.GetNetworkCredential().Password
    )

    $env:SPLUNK_HEC_TOKEN = (
        $SplunkCredential.GetNetworkCredential().Password
    )

    # Configure Shuffle workflow ID
    $env:SHUFFLE_WORKFLOW_ID = "YOUR_WORKFLOW_ID"

    # Execute Python integration
    Set-Location $BasePath

    python $PythonScript

    if ($LASTEXITCODE -ne 0) {
        throw "Python execution failed."
    }

}
catch {

    Write-Error "SOC synchronization failed: $_"

}
finally {

    # Remove temporary credentials
    Remove-Item Env:SHUFFLE_API_KEY -ErrorAction SilentlyContinue

    Remove-Item Env:SPLUNK_HEC_TOKEN -ErrorAction SilentlyContinue

    Remove-Item Env:SHUFFLE_WORKFLOW_ID -ErrorAction SilentlyContinue

}
