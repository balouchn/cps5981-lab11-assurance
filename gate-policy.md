# Gate Policy

> **Status: STARTER POLICY - NOT DEFENSIBLE.**
> Policy version 0.1.0 warns on every finding and blocks nothing.

| Field | Value |
|---|---|
| Policy version | 0.1.0 |
| Owner | UNASSIGNED |
| Last reviewed | - |
| Override procedure | Pull-request review required |

## JSON rules

```json
{
  "policy_version": "0.1.0",
  "owner": "UNASSIGNED",
  "default": "warn",
  "rules": [],
  "exceptions": []
}
```

## Assurance decisions

- `block` fails the gate.
- `warn` passes and requires an explanation.
- `record` passes and is written to the decision record.

Nothing is currently assigned a blocking rule.

