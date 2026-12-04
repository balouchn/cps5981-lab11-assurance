import json
import os
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "run-output"


def normalize_checkov(path):
    findings = []
    if not path.exists():
        return findings
    data = json.loads(path.read_text(encoding="utf-8"))
    failed = data.get("results", {}).get("failed_checks", [])
    for item in failed:
        findings.append({
            "source": "checkov",
            "check": item.get("check_id", ""),
            "level": "block",
            "resource": item.get("resource", ""),
        })
    return findings


def normalize_zizmor(path):
    findings = []
    if not path.exists():
        return findings
    raw = path.read_bytes()
    if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xfe\xff"):
        text = raw.decode("utf-16")
    else:
        text = raw.decode("utf-8")
    data = json.loads(text)
    items = data if isinstance(data, list) else data.get("findings", [])
    for item in items:
        finding = item if isinstance(item, dict) else {}
        findings.append({
            "source": "zizmor",
            "check": finding.get("ident", finding.get("check", finding.get("code", ""))),
            "level": finding.get("severity", finding.get("level", "warning")).lower(),
            "resource": finding.get("location", {}).get("file", "")
            if isinstance(finding.get("location"), dict)
            else str(finding.get("location", "")),
        })
    return findings


def load_policy():
    text = (ROOT / "gate-policy.md").read_text(encoding="utf-8")
    start = text.find("```json")
    if start == -1:
        raise RuntimeError("gate-policy.md has no JSON policy block")
    start = text.find("{", start)
    end = text.find("\n}\n```", start)
    if end == -1:
        raise RuntimeError("gate-policy.md JSON block is incomplete")
    block = text[start:end + 2]
    return json.loads(block)


def matches(rule, finding):
    if "source" in rule and rule["source"] != finding["source"]:
        return False
    if "check" in rule and rule["check"] != finding["check"]:
        return False
    if "level" in rule and rule["level"] != finding["level"]:
        return False
    return True


def evaluate():
    checkov_path = OUTPUT / "checkov.json"
    zizmor_path = OUTPUT / "zizmor.json"

    if not checkov_path.exists():
        raise RuntimeError("Missing evidence: run-output/checkov.json")
    if not zizmor_path.exists():
        raise RuntimeError("Missing evidence: run-output/zizmor.json")

    policy = load_policy()
    findings = normalize_checkov(checkov_path) + normalize_zizmor(zizmor_path)
    rows = []
    counts = {"block": 0, "warn": 0, "record": 0}

    today = date.today()
    for finding in findings:
        decision = None
        reason = ""

        for exception in policy.get("exceptions", []):
            if (
                exception.get("source") == finding["source"]
                and exception.get("check") == finding["check"]
                and exception.get("resource") == finding["resource"]
            ):
                expires = date.fromisoformat(exception["expires"])
                if expires >= today:
                    decision = exception["decision"]
                    reason = exception["reason"]
                else:
                    reason = "Exception expired"

        if decision is None:
            for rule in policy.get("rules", []):
                if matches(rule, finding):
                    decision = rule["decision"]
                    reason = rule.get("reason", "")
                    break

        if decision is None:
            decision = policy.get("default", "warn")
            reason = "Policy default"

        if decision not in counts:
            decision = "block"
        counts[decision] += 1
        rows.append({
            **finding,
            "decision": decision,
            "reason": reason,
        })

    decision = "BLOCKED" if counts["block"] else "PASSED"
    markdown = [
        "# Gate Decision",
        "",
        f"- Decision: **{decision}**",
        f"- Policy: `{policy['policy_version']}`",
        f"- Block: {counts['block']}",
        f"- Warn: {counts['warn']}",
        f"- Record: {counts['record']}",
        f"- Total findings: {len(findings)}",
        "",
        "| Source | Check | Level | Resource | Decision | Reason |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        markdown.append(
            "| {source} | {check} | {level} | {resource} | {decision} | {reason} |".format(**row)
        )

    (OUTPUT / "gate-decision.md").write_text("\n".join(markdown) + "\n", encoding="utf-8")
    print("\n".join(markdown))
    return 1 if decision == "BLOCKED" else 0


if __name__ == "__main__":
    try:
        sys.exit(evaluate())
    except Exception as exc:
        print(f"Gate failed: {exc}", file=sys.stderr)
        sys.exit(1)

