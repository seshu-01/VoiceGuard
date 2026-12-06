
$ErrorActionPreference = "Stop"

if (-not (Test-Path ".venv")) {
    py -3.12 -m venv .venv
}

if (-not (Test-Path ".venv\Scripts\python.exe")) {
    throw "Python virtual environment was not created."
}

$python = ".\.venv\Scripts\python.exe"

& $python -m pip install -e .
& $python -m voiceguard.cli audit `
    --input data/sample_calls.json `
    --output-dir output

Write-Host "VoiceGuard execution completed."
Write-Host "Report: output\audit_report.html"
