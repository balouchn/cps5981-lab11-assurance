# AWS and Google Cloud Control Comparison

| Control objective | AWS mechanism | GCP mechanism | What the scanner found | Neither found |
|---|---|---|---|---|
| No public student data | Private S3 bucket and public-access block | Private bucket IAM policy | S3 ACL/public block and GCP allUsers binding | - |
| Least privilege for the pipeline | Scoped IAM policy instead of `Action *`, `Resource *` | Custom role or workload identity instead of `roles/owner` | Both owner/admin patterns | - |
| Only this pipeline may deploy | Repository-scoped OIDC condition | Workload identity pool and subject/attribute conditions | GCP provider condition; AWS by template review | AWS OIDC trust repository condition |
| Restricted administrative access | Security group permits SSH only from approved CIDRs | Firewall permits SSH only from approved CIDRs | Both 0.0.0.0/0 findings | - |
| Audited change | CloudTrail log validation and complete event coverage | Audit logs and IAM policy logging | AWS CloudTrail settings | GCP data logging was found by template review |
| Secrets not in templates | Secret Manager, no plaintext password | Secret Manager, no startup script password | - | Database password in startup/template data |
| Declared equals deployed | Terraform plan/drift reconciliation | Terraform plan/drift reconciliation | Drift simulation, not provider refresh | - |

## Assurance note

The scanners do not prove the absence of every weakness. Weaknesses hidden by the
rules, including the AWS repository condition and the plaintext database password,
must be found by reading and reviewing the templates.

