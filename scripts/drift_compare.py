import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DECLARED = ROOT / "iac" / "local" / "rendered" / "administration.txt"
DEPLOYED = ROOT / "deployed" / "administration.txt"
REPORT = ROOT / "drift-report.md"


def read(key, path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith(key + "="):
            return line.split("=", 1)[1].strip()
    return None


declared_text = DECLARED.read_text(encoding="utf-8") if DECLARED.exists() else ""
deployed_text = DEPLOYED.read_text(encoding="utf-8") if DEPLOYED.exists() else ""

declared_ssh = read("admin_ssh", DECLARED) if DECLARED.exists() else None
deployed_ssh = read("admin_ssh", DEPLOYED) if DEPLOYED.exists() else None
open_port = read("open_port", DEPLOYED) if DEPLOYED.exists() else None
source = read("source", DEPLOYED) if DEPLOYED.exists() else None

drift = declared_ssh != deployed_ssh or open_port == "22" and source == "0.0.0.0/0"

if drift:
    report = [
        "# Drift Report",
        "",
        "- Status: **DRIFT FOUND**",
        "- Exit code: `2`",
        "",
        "| Setting | Declared | Deployed |",
        "|---|---|---|",
        f"| admin_ssh | {declared_ssh or 'missing'} | {deployed_ssh or 'missing'} |",
        f"| port 22 source | absent/restricted | {source or 'missing'} |",
    ]
else:
    report = [
        "# Drift Report",
        "",
        "- Status: **NO DRIFT**",
        "- Exit code: `0`",
        "",
        "| Setting | Declared | Deployed |",
        "|---|---|---|",
        f"| admin_ssh | {declared_ssh or 'missing'} | {deployed_ssh or 'missing'} |",
    ]

REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")
print("\n".join(report))
sys.exit(2 if drift else 0)

