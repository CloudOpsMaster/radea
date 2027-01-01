# Product release acceptance gates

Target: stable v1.0.0, subject to verified acceptance. This document defines requirements, not completed features.

- [ ] Audit all 80 original articles against implementation, tests, runnable examples and recorded evidence; explicitly document unsupported claims.
- [ ] Preserve offline deterministic analysis and optional AI providers; never let model output bypass policy gates.
- [ ] Provide a versioned Python package and OCI image, optional Helm installation, and portable CI integration with documented exit codes and JSON reports.
- [ ] Verify least-privilege Kubernetes RBAC, non-root containers, resource limits, secret redaction, prompt injection resistance and dependency/container scanning.
- [ ] Test install, upgrade, uninstall, failure handling, and isolated practical scenarios; compare competitors on identical fixtures.
- [ ] Publish checksums, SBOM and provenance; verify package version matches the immutable release tag.
- [ ] Resolve release run 52849705397: v1 tag did not match package version 0.3.0rc2. Preserve the version validation guard.
- [ ] Require successful CI and reviewed pull request before merging to main or publishing a stable release.

Do not claim release readiness until the evidence for each gate is recorded. Keep production access read-only by default and require explicit authorization for mutations.
