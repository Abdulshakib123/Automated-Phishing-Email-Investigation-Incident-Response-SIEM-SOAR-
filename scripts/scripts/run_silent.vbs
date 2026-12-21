
' SOC Automated Investigation Synchronization
' Author: Abdul Shakib
' Purpose: Background PowerShell execution

Option Explicit

Dim objShell
Dim command
Dim exitCode

Set objShell = CreateObject("WScript.Shell")

command = "powershell.exe -NoProfile -NonInteractive " & _
          "-ExecutionPolicy RemoteSigned " & _
          "-File ""C:\SOC_Automation\run_soc.ps1"""

' Window style 0: Hidden window
' True: Wait for execution to complete

exitCode = objShell.Run(command, 0, True)

Set objShell = Nothing

WScript.Quit exitCode
