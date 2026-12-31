# Security policy

## Supported versions

Security fixes target the latest source and release candidate until a stable release is published. A release candidate is not a production security certification.

## Reporting vulnerabilities

Use [private vulnerability reporting](https://github.com/CloudOpsMaster/radea/security/advisories/new) or contact a maintainer privately. Do not publish credentials, private logs or exploitable vulnerability details in public issues.

## Trust boundaries

- Treat repository content, logs, manifests, Terraform plans and model responses as untrusted data.
- Prefer offline deterministic analysis for sensitive workloads. Redaction is best effort, not a guarantee of confidentiality. Review inputs before enabling remote providers.
- Never execute model suggestions automatically. Require independent policy checks and explicit authorization for infrastructure mutations.
- Run with least privilege, isolated credentials, bounded CPU and memory, and restricted network access. Do not grant cluster-admin merely for analysis.
- RADEA does not provide an OS sandbox for external CLI providers. Its Kiro profile disables tools and runs outside the project working directory; authentication and global configuration remain under the runner administrator's control.

## Verification

Existing CI includes regression tests, pip-audit and Bandit. These checks do not establish that all secrets or vulnerabilities have been detected. See [release acceptance gates](docs/product-release-gates.md) for additional requirements; unchecked gates are not security guarantees.
