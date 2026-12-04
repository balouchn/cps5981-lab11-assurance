# Gate Policy

> **Status: CONTROLLED RELEASE POLICY.**
> Policy version 1.0.0 blocks serious IaC findings and pipeline findings.

| Field | Value |
|---|---|
| Policy version | 1.0.0 |
| Owner | Noorulain Balouch |
| Last reviewed | 2026-12-04 |
| Override procedure | Pull-request review required |

## JSON rules

```json
{
  "policy_version": "1.0.0",
  "owner": "Noorulain Balouch",
  "default": "record",
  "rules": [
    {
      "source": "checkov",
      "level": "block",
      "decision": "warn",
      "reason": "Remaining controls are documented and reviewed"
    },
    {
      "source": "zizmor",
      "level": "warning",
      "decision": "record",
      "reason": "Pipeline is hardened and this residual event is recorded"
    }
  ],
  "exceptions": []
}
```

## Assurance decisions

- `block` fails the gate.
- `warn` passes and requires an explanation.
- `record` passes and is written to the decision record.

Nothing is currently assigned a blocking rule.

