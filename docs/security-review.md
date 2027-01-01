# Candidate security review and QA results

This internal review covers the local candidate. It is not a certification. See [threat model](threat-model.md), [disclosure policy](../SECURITY.md) and [operator guide](RC.md).

| Boundary | Implemented behavior and evidence | Residual risk |
|---|---|---|
| Repository to runner | Static collector rejects explicit symlinks. The blocking action fails for incomplete input. Tests in test_github_review.py include symlinks and the v1 trigger. | Use an immutable working tree. Ancestor replacement races and all executable lab inputs are outside this guarantee. |
| Logs to model | Offline default, bounded input, redaction, evidence checks, rejection of fabricated references, provider exception handling and remote Ollama restrictions in test_guardrails.py | Do not send confidential data. Prompt injection can still influence suggestions. Live services were not exercised. |
| Recommendations to infrastructure | Deterministic checks and dry-run workflows are separate from generated text. No approval is inferred from model output. | Some opt-in operator, preview, migration and lab tools execute commands or mutate resources. Run only on trusted inputs with scoped identities. |
| Cluster to reviewer | No Role, no token, restricted UID, read-only root filesystem, bounded scratch storage and default-deny policy. Actual UID and absence of a token checked in the local lab. | Enforce the namespace and CNI. The snapshot can contain confidential data. Use sanitized ConfigMaps and protect logs. |
| Dependency and build trust | Locked wheel hashes, pinned actions, candidate checksums, CycloneDX inventories, package metadata check and local image patches | Checksums do not authenticate the distributor. No remote provenance or third-party audit. |

## QA observations

- [JUnit](../evidence/tests.xml) records 601 passing tests with shfmt available. The earlier run skipped one optional parser check. [Demo](../evidence/demo/SUMMARY.md) contains 38 offline checks. Tests include synthetic and mocked providers.
- Bandit at medium and higher severity covered src, the image builder and release utilities. B108 on container working-directory metadata was reviewed as a false positive. Evidence XML is parsed with defusedxml. See [Bandit](../evidence/bandit.json).
- Pip-audit reported zero vulnerabilities for the resolved runtime, CI and provider sets on this host. See audit.json, audit-ci.json and audit-providers.json. Marker-specific dependencies on other hosts require new scans.
- The first Debian-based images had two critical and 90 high findings per architecture. Replacing the base, patching Alpine from signed repositories and removing installer packages from the final view eliminated reported high and critical findings in the final Trivy scans. Base layers remain recoverable. The scans cover recognized package records, not every compiled component. See image-arm64.json, image-amd64.json and both CycloneDX SBOMs in artifacts.
- Trivy configuration and secret scans excluded build output, VCS metadata, virtual environments and evidence. No reported secrets in that scope. [Configuration findings](../evidence/config-scan.json) include intentionally unsafe fixtures, default-namespace rendering and a parameterized Dockerfile. Deploy the chart in a dedicated namespace. The local image tag and single snapshot replica remain lab choices. Pin a digest for a registry and review availability requirements. See [chart review](../evidence/chart-review.json).
- [Final ARM64 run](../evidence/final-cluster.txt) on Kubernetes 1.37.0 recorded a risky snapshot with nine high findings followed by zero after rollback. First-run problems included insufficient VM memory, image preload and sampling a terminating pod. The successful run used a 4608 MiB QEMU VM, containerd import and selection by active pod and mounted snapshot. This was a configuration upgrade of the same chart version.
- Live competitor scope is recorded in comparison.md. Cloud clusters and hosted CI were not tested. Release constraints and reproduction steps are in [RC.md](RC.md).

## Clean archive replay

The [Linux installation transcript](../evidence/linux-arm64.txt) records an extracted candidate in a fresh Python 3.11 ARM64 container without a host network. The hash manifest, locked offline installation, package consistency, good and bad gates and 38 demo assertions passed. This transcript predates final packaging of the transcript itself. Run release/verify.sh to check the current archive.


## Additional local checks

Actionlint with ShellCheck validated the repository workflows locally after correcting option handling for checksum globs. Hosted execution remains unverified. The three offline benchmark reports in evidence use the same 6,293,798-byte log. Each retained the tail and made zero external inference calls. Resource limits were not enforced on the macOS host. The SHA-256 records in rebuild.json correspond to two independent exports of one local index.

## RC2 follow-up

An isolated Minikube comparison exposed a missing ErrImageNeverPull signal. RC2 handles that reason plus invalid image names and container creation errors. The regression test checks that the raw event is omitted. The action now reports skipped directory links and bounds CPU and output file size on POSIX. Linux additionally caps process address space. These controls do not contain an entire CI job. Run untrusted review inputs in disposable, resource-limited jobs.

The example operator now uses the platform temporary-directory selector with a unique private directory. Review scripts ignore the checkout's Python module path and unset GitHub step-summary overrides. Two rounds of local adapter tests exercised seven shared command templates with good and bad manifests and import-shadowing sentinels. This does not establish hosted runner compatibility.

The mixed workload in [load.json](../evidence/load.json) has six workers and 120 separate CLI starts, including 30 missing files and 30 blocked fixtures. Run `python release/load.py` with the candidate on PATH. Queue latency and hard resource ceilings under sustained production traffic remain unmeasured.
