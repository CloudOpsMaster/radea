# ruff: noqa: E501
"""Rebuild the bounded case catalog from the local evidence set."""

import json
import re
import shlex
import sys
from pathlib import Path as P

from defusedxml import ElementTree as ET

mods = """integrations/github core/offline @test_scaffold @code @ci @flaky @ci_timing @changelog pipeline_debug/observe pilot
iac_review @dockerfile @kube_health @rightsize @helm_matrix @tf cli incident_triage prometheus cli
@ci_translate @ci_graph @contracts @shell_graph helpdesk @ci_translate migration @rebuild cutover pilot
iac_review core/sanitizer @rbac_access @dependencies @threat core/llm @sbom @secret_migration core/offline core/results
scaffold helpdesk incident_triage kube_capture pilot core/contracts prompt_kit api learning pilot
@k8s @k8s @k8s cli gitops @k8s @k8s cutover_rehearsal @workload feature_flags
@k8s @k8s @helm_matrix @manifest_diff @dockerfile @dockerfile @image_signature @k8s @dependencies @k8s
crd_validate gitops @k8s kube_smoke cli preview @k8s @rightsize cli kube_debug_plan""".replace(
    "@", "static_review/"
).split()
hashes = json.loads(P("evidence/articles.json").read_text())
urls = [hashes[f"{i:02}"]["url"] for i in range(1, 81)]
accept = P("labs/acceptance.txt").read_text().splitlines()
rows = [
    r.strip("|").split(" | ")
    for r in P("docs/feature-matrix.md").read_text().splitlines()
    if re.match(r"^\| \d+ \|", r)
]
sc = P("labs/scenarios.txt").read_text().splitlines()
if not len(accept) == len(sc) == len(rows) == len(set(urls)) == len(mods) == 80:
    raise ValueError("Expected 80 cases")
xml = ET.parse("evidence/tests.xml")


def emit(path, content):
    if sys.argv[1:] == ["--check"]:
        if path.read_text() != content:
            raise ValueError(f"Evidence mismatch in {path}")
    elif not sys.argv[1:]:
        path.write_text(content)
    else:
        raise ValueError("Use --check or no arguments")


matrix = [
    "# Article traceability",
    "",
    "The checks below cover one bounded exercise per article. A passing fixture establishes the indicated behavior only. Source headings and hashes identify the reviewed publication. Historical coverage labels in the upstream matrix do not constitute certification.",
    "",
    "| Article | Requirement | Implementation | Test | Practical case | Evidence |",
    "|---|---|---|---|---|---|",
]
for i, (url, r, line, mod) in enumerate(zip(urls, rows, sc, mods), 1):
    n = f"{i:02}"
    heads = hashes[n]["sections"]
    _, title, cap, req, _, scope = r
    scope = scope.strip()
    q, problem, fix = line.split("|")
    q = q.split(":")
    ((test, fn),) = [
        (p, m)
        for p in P("tests").glob("test_*.py")
        if len(q) == 1 or q[0] in p.stem
        for m in re.findall("def (test_" + re.escape(q[-1]) + r"\w*)", p.read_text())
    ]
    checks = [
        e
        for e in xml.iter("testcase")
        if e.get("classname") == "tests." + test.stem and e.get("name").split("[")[0] == fn
    ]
    ids = {52: ["001", "015", "016"], 56: ["001", "002"], 77: ["025", "026", "027"]}.get(i)
    if ids:
        checks = [e for e in checks if any(e.get("name") == fn + "[K8S" + k + "]" for k in ids)]
        if len(checks) != len(ids):
            raise ValueError(n)
    if not checks or any(len(e) for e in checks):
        raise ValueError(n)
    src = P("src/radea") / mod
    if i in (72, 73):
        src = P("tools/k8s_message_controller.py")
        req = (
            "The controller is exercised with a stateful API double. No live writes are authorized."
        )
    if i == 75:
        src = P("src/radea/kube_smoke.py")
        req = "The local HTTP server supplies healthy and degraded routes. Rollout status is simulated."
    if not src.exists():
        src = src.with_suffix(".py")
    if not src.exists():
        raise ValueError(src)
    cmd = f"{test}::{fn}"
    if ids:
        cmd = " ".join(shlex.quote(str(test) + "::" + e.get("name")) for e in checks)
    detail = "Repeat with a known-good input and retain the report."
    if scope and scope != "—" and "Minikube" not in scope and i not in (72, 73, 75):
        detail = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", scope)
    if i in (72, 73):
        detail = (
            "Run the separate operator lab only on a disposable cluster for end-to-end validation."
        )
    if i == 75:
        detail = "Use the live cluster lab for Service DNS, admission and CNI checks."
    matrix.append(
        f"| [{n} {title}]({url}) | {cap} | [{src.name}](../{src}) | [`{fn}`](../{test}) | [{problem}](../labs/{n}.md) | [PASS × {len(checks)}](../evidence/tests.xml) |"
    )
    emit(
        P("labs/" + n + ".md"),
        f"""# {n} · {title}

**Business problem.** {problem}.

**Architecture.** The local test harness drives {cap} through the RADEA code in [`{src}`](../{src}). {req}

**Prerequisites and setup.** From the distribution root follow [lab setup](README.md). Use the isolated test environment. The [fixture and assertions](../{test}) define the inputs for `{fn}`.

**Failure scenario.** {problem}. Use the fixture as a controlled reproduction or a safe comparison baseline. Inspect its assertions before adapting it to another workload.

**Run the RADEA exercise**

```sh
python -m pytest -v {cmd}
```

**Expected result.** {accept[i - 1]}

**Observed result.** {len(checks)} test variant(s) passed in {sum(float(e.get("time")) for e in checks):.3f} s of test time. Search [JUnit evidence](../evidence/tests.xml) for `{fn}`. This result covers the selected fixture only.

**Remediation.** {fix}.

**Verification.** Rerun the selected test and check the asserted result. {detail}

**Cleanup.** Pytest manages temporary fixture directories. Discard the disposable lab environment after the last case.

**Related article.** [{title}]({url}) · {heads[0]}
""",
    )
emit(P("docs/traceability.md"), "\n".join(matrix) + "\n")
