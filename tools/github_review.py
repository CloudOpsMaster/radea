"""GitHub composite action entry point. Import only the action's own checkout."""

import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from radea.static_review import code, runner  # noqa: E402
from radea.static_review.files import SKIP_DIRS  # noqa: E402
from radea.static_review.findings import SEVERITY_ORDER, exit_code  # noqa: E402

CHECKS = {
    "ci": runner.run_ci,
    "docker": runner.run_dockerfile,
    "terraform": runner.run_terraform,
    "kubernetes": runner.run_k8s,
    "code": code.review,
    "tests": runner.run_tests,
}


def limit_runner():
    if os.name != "posix":
        return
    import resource

    # Bound untrusted checkout analysis on POSIX runners.
    for limit, ceiling in [(resource.RLIMIT_CPU, 90), (resource.RLIMIT_FSIZE, 8 << 20)]:
        soft, hard = resource.getrlimit(limit)
        if soft == resource.RLIM_INFINITY or soft > ceiling:
            resource.setrlimit(limit, (min(ceiling, hard) if hard >= 0 else ceiling, hard))
    if sys.platform.startswith("linux"):
        soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        if soft == resource.RLIM_INFINITY or soft > 1024**3:
            limit_as = min(1024**3, hard) if hard >= 0 else 1024**3
            resource.setrlimit(resource.RLIMIT_AS, (limit_as, hard))


def main():
    limit_runner()
    requested = os.environ.get("REVIEW_CHECKS", "auto").strip().lower()
    threshold = os.environ.get("REVIEW_THRESHOLD", "never").strip().lower()
    names = {name.strip() for name in requested.split(",")}
    if "helm" in names:
        names.remove("helm")
        names.add("kubernetes")
    if requested == "auto":
        names = set(CHECKS)
    if names - CHECKS.keys() or threshold not in {"never", "high", "medium", "low"}:
        print("::error::Invalid RADEA checks or fail-on. See action.yml.")
        return 1
    if not any(p.name != ".git" for p in Path.cwd().iterdir()):
        print("::error::Empty workspace. Run actions/checkout before RADEA.")
        return 1

    SKIP_DIRS.update({".pipeforge", ".terraform", ".nox", ".radea-action"})
    lines = [
        "## RADEA review",
        "",
        f"Finding threshold: **{threshold}**",
        "",
        "| Check | Files | High | Medium | Low | Skipped |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    status = 0
    details = []
    total = 0
    for name, check in CHECKS.items():
        if name not in names:
            continue
        report = check((".",), 8 * 1024 * 1024)
        summary = report["summary"]
        counts = summary["by_severity"]
        skipped = len(report["skipped"])
        if threshold != "never" and (skipped or summary.get("truncated")):
            lines.append(f"| {name} (incomplete review) | | | | | {skipped} |")
            status = max(status, 1)
        files = summary["files"]
        total += files
        lines.append(
            f"| {name} | {files} | {counts['high']} | {counts['medium']} | "
            f"{counts['low']} | {skipped} |"
        )
        status = max(status, exit_code(report, threshold))
        details.extend(report["findings"])
        if summary.get("truncated"):
            lines.append(f"| {name} (truncated) | | | | | |")
    if not total:
        lines.extend(["", "No supported files were reviewed. Check the checkout and filters."])
        if threshold != "never":
            status = 1
    if details:
        lines.extend(["", "### Findings", ""])
        details.sort(key=lambda item: SEVERITY_ORDER[item["severity"]])
        for item in details[:50]:
            # Never print source evidence, user content or executable workflow commands.
            path = re.sub(r"[^\w./ -]", "_", item["path"])[:200]
            lines.append(
                f"- **{item['severity']}** `{item['rule']}` `{path}:{item['line'] or '-'}` "
                f"{item['title']}"
            )
        if len(details) > 50:
            lines.append(f"Showing 50 of {len(details)} reported findings.")
        lines.extend(
            [
                "",
                "[Rule descriptions and fixes](https://github.com/CloudOpsMaster/radea/blob/main/docs/rules.md)",
            ]
        )
    text = "\n".join(lines) + "\n"
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as stream:
            stream.write(text)
    return status


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, MemoryError, RecursionError):
        print("::error::Input could not be reviewed safely. Check size, format and permissions.")
        raise SystemExit(1) from None
