> Historical RC2 acceptance record. See [1.0.0 release notes](RELEASE_NOTES.md) for current installation and accepted limitations.

# RADEA 1.0.0rc2 · local acceptance record

**Release candidate, 1 January 2027.** The archive filename identifies the requested target. The Python version is 1.0.0rc2 and the Helm chart is 1.0.0-rc.2. Neither is approved for stable publication.

## Quick start and installation

Use a fresh directory and a trusted checksum from the distributor. Compare the external SHA-256 before extracting. Run the following from the extracted directory on Linux with glibc, CPython 3.11, venv, pip, a POSIX shell and sha256sum. The bundled wheels support x86-64 and ARM64. No registry or model account is required.

```sh
sha256sum -c SHA256SUMS >/dev/null
sh release/install.sh "$HOME/radea-rc-env"
export PATH="$HOME/radea-rc-env/bin:$PATH"
export RADEA_MODEL=offline
radea debug --log examples/logs/failed-build.log --output json
sh ci/linux/review.sh examples/k8s/good.yaml
```

For the complete clean installation and demonstration run `sh release/verify.sh`. It creates its own disposable environment. Developers can follow [lab setup](../labs/README.md). See the [CLI reference](cli-reference.md), [architecture](architecture.md), [offline behavior](offline.md), [security review](security-review.md), [comparison](comparison.md) and [80 cases](traceability.md).

## Flagship demonstration · from a failed build to a release decision

Run `python tools/run_demo.py --output-dir ./demo-run` with a new destination. Show the build hypothesis in report 01 and locate its supporting log evidence. Ask the audience whether a plausible explanation can authorize a deployment. Compare the blocked deletion in 05 with the allowed plan in 06. Move to 10 and 15 for unsafe and corrected Kubernetes inputs. Contrast the same release decision with adequate evidence, one observation and five failures in 16–18. Close with the human handoff in 23. The test ends with a recorded decision. No rollback command is executed against an application. Compare with the [recorded summary](../evidence/demo/SUMMARY.md). Discard only your disposable output directory.

## Configuration and trust boundaries

The CLI and Python facade use the same service for draft analysis. See [the public API test](../tests/test_api.py) for typed requests and injected clients. Deterministic checks use their own rule modules. The review action selects those modules directly. CLI JSON contains the detailed report. The GitHub summary is a redacted projection. Do not parse the Markdown as a stable JSON API.

| Setting | Default | Operating guidance |
|---|---|---|
| RADEA_MODEL | offline | Select a provider only after reviewing the data boundary. No live model calls were tested here. |
| RADEA_AUDIT_DIR | ~/.radea | Choose a private, writable location. Set retention locally. |
| RADEA_MAX_INPUT_BYTES | 8388608 | Per input, range 65536–33554432. Monitor total workload separately. |
| RADEA_MAX_LOG_CHARS | 32000 | Range 2048–128000. Check omissions before interpreting results. |
| RADEA_SANITIZE | true | Leave enabled. Supply sanitized fixtures even for offline runs. |
| RADEA_ALLOW_REMOTE_OLLAMA | false | Retain the local boundary unless the endpoint is explicitly trusted. |

## Integration and compatibility

See [CI integration](ci-integration.md). On prepared runners with a trusted copy of RADEA use `sh ci/linux/review.sh manifests/`. Exit 0 means below the high threshold, 2 means findings reached it. Treat all other nonzero exits as failed analysis. Also inspect skipped and truncated inputs. Never execute a helper from an untrusted pull request with privileged credentials.

| Environment | Entry point | Evidence boundary |
|---|---|---|
| GitHub Actions | action.yml, ci/github-actions | Local action runner tests. Pin a reviewed commit after publication. |
| GitLab, Jenkins, Azure, Bitbucket, CircleCI | ci/gitlab-ci, ci/jenkins, ci/azure-devops, ci/bitbucket, ci/circleci | Templates only, hosted runs outstanding |
| TeamCity | ci/teamcity/review.kts | Insert inside the trusted build steps block |
| Tekton | ci/tekton/task.yaml | Preload the candidate on the node and bind a read-only source workspace |
| Argo CD | ci/argocd/application.yaml | Set approved mirror, commit and sandbox project. Manual sync only. |
| Flux | ci/flux/release.yaml | Suspended example. Review the source and namespace before enabling reconciliation. |
| macOS ARM64 | Development suite | CPython 3.11.3 |
| Linux ARM64 | Docker archive on containerd, Kubernetes 1.37.0 | Local Minikube QEMU. No cloud claims. |
| Linux AMD64 | Docker archive and wheelhouse | Offline CPython 3.11 install and 38/38 demos under QEMU TCG. Image filesystem CLI passed 0/9 fixture checks. Native hardware and Docker engine validation outstanding. |
| EKS, GKE, AKS, OpenShift, K3s | No verified version | Check identity, image policy, admission and CNI in a separate sandbox. |

## Kubernetes runbook

Use a disposable cluster with a dedicated kubeconfig. Confirm the context before every operation. Load the matching Docker archive into the node runtime. For Docker use `docker load -i artifacts/radea-arm64.tar` and `docker run --rm --network none radea:1.0.0rc2 --help`. For Minikube use image load or containerd import on the local node. The chart assumes a preloaded image with pull policy Never. For a reviewed private mirror supply an immutable reference and an appropriate pull policy.

```sh
helm lint charts/radea
helm template trial charts/radea --namespace verification
helm install trial artifacts/radea-1.0.0-rc.2.tgz -n verification --create-namespace --wait
kubectl -n verification create configmap risky --from-file=manifest.yaml=examples/k8s/bad.yaml
helm upgrade trial artifacts/radea-1.0.0-rc.2.tgz -n verification --set snapshot=risky --wait
kubectl -n verification get pods -l app.kubernetes.io/instance=trial
helm rollback trial 1 -n verification --wait
helm history trial -n verification
helm uninstall trial -n verification
kubectl -n verification delete configmap risky
```

The deployment reads a ConfigMap file once per minute. The default is an inert sample. To assess another workload provide a sanitized manifest under manifest.yaml in the same namespace. The report is written to stdout. Readiness means the analyzer ran, regardless of findings. During updates select the active, non-terminating pod matching the expected input volume before checking its logs. There is no API token or RBAC grant. NetworkPolicy enforcement depends on the CNI. The deployed reviewer has no live cluster discovery. Use the separately authorized capture workflow for live evidence.

## Upgrade, rollback and troubleshooting

Keep the previous environment and reports. Install the candidate in a new path, replay representative inputs, compare JSON and process exits, then switch PATH. Restore the previous PATH on regression. For Helm choose the last healthy revision from history. Verify both the input and the running image ID. Use different immutable digests between releases.

- A missing wheel usually indicates a different OS, ABI or architecture. Do not disable hash checks. Use the appropriate locked development installation.
- If the action reports no input, verify checkout, paths, skips and size limits. Supply regular files instead of links.
- For ErrImageNeverPull inspect the node runtime, platform and tag. Loading into a host-only image store will not populate the VM.
- An offline draft may abstain. Inspect retained evidence and rules before escalating to an optional model.

## Release engineering and remaining gates

Integrated main 76d9d64, fast-forwarded the one-step contribution 593f12a, and recovered the acceptance checklist from d45e36e. Retained main's security policy. The action alias v1 no longer matches the release trigger. Full three-component stable tags and numbered rc tags still require an exact wheel metadata match. Check this on GitHub before promotion. No remote release has been triggered.

Use the locked development environment. Stage reviewed changes in the local checkout and run `sh release/rebuild.sh`. It exports the Git index twice, builds with a fixed epoch, normalizes source and Helm metadata, compares bytes and runs strict Twine checks. Save the final JSON line as evidence/rebuild.json. Fetch each Python 3.13 Alpine base by the digest in evidence/alpine-ARCH.txt with crane pull into a Docker archive. The bundled architecture-specific patch layers contain the signed-repository Alpine package updates used in this build. Verify their hashes before reuse. Run `python tools/image_archive.py arm64 /path/to/arm64-base.tar` or substitute amd64. The builder uses local wheels, drops pip from the runtime view and sets UID 65532. Rebuild patch layers when changing the base. Run Helm package, rescan, regenerate SBOMs and refresh evidence before accepting any rebuild. The Python wheel, sdist and packaged Helm chart matched across two clean trees on the same host. Cross-toolchain and cross-host identity remain unverified.

Run `python release/gates.py --candidate` with locked development tools for recorded evidence checks. The stable gate deliberately fails closed. Open work includes independent article acceptance beyond the bounded exercises, other architectures and hosted CI, comparative live benchmarks, verification of network isolation under enforcing CNI, artifact provenance and independent rebuild, and maintainer approval. The existing GitHub publishing workflow covers Python distributions only. Local image and Helm release automation still requires integration. No automatic promotion is authorized.

## Local checkpoints

Use the source checkout for rebuilds. Run `python release/bundle.py` there after staging reviewed source files and validating artifacts and evidence. This writes the target archive in the parent directory. Keep the detached SHA-256 outside the archive. The program exports tracked files and working-tree content from the evidence and artifacts folders. Review both directories for secrets first. The extracted distribution has no Git history. Its verification and installation scripts work without Git.


## Evidence replay

Run `python release/catalog.py --check` with development dependencies to verify each selected test and compare all 80 rendered cases against the recorded JUnit report. The generator reads the article index, case descriptions and acceptance statements locally. A changed test name, missing case or skipped variant requires review. Regenerate only after testing the revised mapping.

The AMD64 replay used a no-network QEMU system VM on ARM64 with a Linux x86_64 kernel. The extracted Alpine image filesystem ran the RADEA entry point. A separate Debian Python 3.11 root within the VM ran the archive verification script. See [emulated results](../evidence/linux-amd64-qemu.txt). Use the version printed by the verification transcript to identify the tested payload. No native AMD64 claim is made.

The example controller now verifies namespace and ownership before reconciling a ConfigMap and avoids updates during deletion. The timeout and conflict cases use an API double. A live controller rerun is still required before promotion. The Helm deployment of the snapshot reviewer is independent of this example.
