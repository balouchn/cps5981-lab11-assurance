# CPS 5981 Lab 11 - Secure CI/CD and Infrastructure-as-Code Assurance

This repository implements the Lab 11 assurance workflow. It never creates or applies
resources to AWS or Google Cloud. Terraform is used for static scanning and local
rendering only.

## Project structure

- `iac/aws/` - vulnerable starter AWS Terraform
- `iac/gcp/` - vulnerable starter Google Cloud Terraform
- `iac/local/` - local Terraform provider declaration used for drift
- `deployed/` - simulated deployed state
- `gate/` - policy evaluator
- `gate-policy.md` - versioned release policy
- `scripts/` - drift comparison helper
- `.github/workflows/` - assurance and drift workflows
- `run-output/` - raw scan and gate evidence
- `control-comparison.md` - AWS/GCP control comparison

## Required runs

| Run | State | Expected result |
|---|---|---|
| A | Starter files and policy v0.1.0 | Passed |
| B | Policy v1.0.0 on a pull request | Blocked |
| C | Infrastructure and pipeline remediated | Passed |
| D1 | Seeded SSH drift in deployed state | Failed |
| D2 | Drift reconciled by pull request | Passed |

The actual GitHub Actions run links and raw evidence are recorded in
`run-output/RUN_RECORD.md` after GitHub execution.

## Local checks

```powershell
python gate/evaluate.py
python scripts/drift_compare.py
python -m unittest discover -s tests
```

Checkov and zizmor are also run by GitHub Actions.

