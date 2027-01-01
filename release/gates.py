"""Fail closed when mandatory evidence or maintainer review is missing."""

import json
import sys
from pathlib import Path

from defusedxml import ElementTree as ET

root = Path(__file__).resolve().parents[1]
e = root / "evidence"
suite = ET.parse(e / "tests.xml").find("testsuite")
checks = {
    "suite": int(suite.get("tests")) >= 589
    and all(suite.get(k) == "0" for k in ("failures", "errors", "skipped")),
    "demo": "38/38" in (e / "demo/SUMMARY.md").read_text(),
    "cases": all((root / f"labs/{n:02}.md").exists() for n in range(1, 81)),
    "bandit": not json.loads((e / "bandit.json").read_text())["results"],
    "rollback": "Rollback was a success" in (e / "final-cluster.txt").read_text(),
}
for arch in ("arm64", "amd64"):
    results = json.loads((e / f"image-{arch}.json").read_text())["Results"]
    checks[arch] = {"os-pkgs", "lang-pkgs"} <= {r["Class"] for r in results} and not any(
        v["Severity"] in ("HIGH", "CRITICAL") for r in results for v in r.get("Vulnerabilities", [])
    )
for lock in ("audit", "audit-ci", "audit-providers"):
    deps = json.loads((e / f"{lock}.json").read_text())["dependencies"]
    checks[lock] = bool(deps) and all(d.get("vulns") == [] for d in deps)
for name, ok in checks.items():
    print("PASS" if ok else "FAIL", name)
if not all(checks.values()):
    sys.exit(1)
if sys.argv[1:] != ["--candidate"]:
    print("Stable release blocked. See docs/RC.md for required external validation and approval.")
    sys.exit(2)
