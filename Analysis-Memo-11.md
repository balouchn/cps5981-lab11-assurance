# Analysis Memo 11

## Target environment requirement

The local Terraform demonstration represents the deployed administrative boundary,
but a real deployment must also provide an approved administrative source range,
network service account access, and a deployment identity whose permissions are
limited to the specific resources used by the advising system.

## Failure mode if someone else deploys it

If an operator deploys the initial template without the reviewed control gates,
student data could be publicly accessible, the deployment identity could receive
broader privileges than necessary, port 22 could be reachable from any internet
address, and administrative changes might occur without an audit trail. GitHub
Actions would execute with broader repository permissions if the starter workflow
were reused unchanged.

## Assurance response

The Lab 11 implementation prevents those mistakes from reaching `main` by
combining a pull request, a required assurance check, a branch ruleset,
CODEOWNERS, scanner evidence, a versioned policy, and drift reconciliation.
The IaC scanner does not inspect every environment requirement, so template
review and policy exceptions remain necessary.

