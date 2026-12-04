$ErrorActionPreference = "Stop"

New-Item -ItemType Directory -Force run-output | Out-Null
checkov -d iac/aws -d iac/gcp --framework terraform --output json --output-file-path run-output
if ($LASTEXITCODE -ne 0) { Write-Host "Checkov reported findings; continuing to gate." }
if (Test-Path run-output/results_json.json) { Move-Item -Force run-output/results_json.json run-output/checkov.json }
zizmor --offline --format json .github/workflows | Out-File -Encoding utf8 run-output/zizmor.json
python gate/evaluate.py
exit $LASTEXITCODE

