# Tool selection and evidence

The choice depends on where the evidence lives and who can act on it. These are documentation-based integration assessments. See the RC2 measurements below for four tested workflows. Vendor fees and comparable cross-product memory use remain unmeasured.

| Tool and primary reference | Good fit and integration | Information and operating cost to evaluate |
|---|---|---|
| RADEA | Replay a sanitized build, plan or manifest without a cluster. Local CLI or Python installation. | Runner CPU and evidence retention. No model fee in offline mode. Static evidence can go stale. |
| [K8sGPT](https://docs.k8sgpt.ai/) | Kubernetes analyzers and explanations. Compare findings on one namespace. | Review kubeconfig scope and backend selection. Account for model and operator costs where enabled. |
| [HolmesGPT](https://github.com/HolmesGPT/holmesgpt) | Agent investigation across configured tools. Provide a sanitized incident as a starting point. | Limit tool credentials and track inference requests, tool calls and retrieved context. |
| [Robusta](https://docs.robusta.dev/master/) | Event-driven enrichment and playbooks. Use a redacted RADEA report as handoff material. | Inventory integrations, workload permissions, outbound destinations and continuous resource use. |
| [Komodor](https://komodor.com/) | Evaluate managed Kubernetes operational investigation and change context. | Obtain a quote and validate tenant boundaries, agent privileges, retention and ingestion volume. |
| [Trivy](https://trivy.dev/docs/latest/guide/) | Scan image and filesystem, supply findings for vulnerability triage. Used in this RC. | Budget for database updates, cache and artifact visibility. |
| [Checkov](https://www.checkov.io/) and [Kubescape](https://kubescape.io/docs/) | Run IaC and Kubernetes posture checks alongside the local review. | Keep independent severity mappings and separate repository from cluster credentials. |
| [Kyverno](https://kyverno.io/docs/) and [OPA](https://www.openpolicyagent.org/docs/) | Enforce approved policy at admission or CI. Route suggestions through review. | Maintain policy tests and measure admission latency and failure modes. |
| [Argo Rollouts](https://argo-rollouts.readthedocs.io/en/stable/) | Let the controller handle traffic. Compare its metrics with the offline canary fixture. | Verify controller RBAC, traffic provider and metric query cost. |

These handoffs are design patterns unless an executable integration is explicitly identified. For a fair trial, freeze versions, workload and evidence window. Measure static tools over the same rendered good and bad manifests. Separately replay the incident in an isolated namespace for live tools with equal read scope. Record setup minutes, cold and warm latency, peak RSS, idle memory, false positives, outbound bytes, token counts and quoted fees. A missing mode is unmeasured. Avoid ranking agent diagnosis by static lint speed.

Local baseline in [benchmark.json](../evidence/benchmark.json) used twelve separate invocations of `radea k8s-review examples/k8s/bad.yaml --output json` on macOS ARM64. Every invocation returned 2 and nine high findings. Median wall time was 148.5 ms and peak child RSS was 29.3 MiB. Time each subprocess with Python time.monotonic and read resource.getrusage(RUSAGE_CHILDREN).ru_maxrss in a fresh parent. macOS reports bytes, Linux reports KiB.

## RC2 measurements on one Apple Silicon laptop

A local Kubernetes 1.37 Minikube namespace contained a Pod with an absent image and pull policy Never. The prior release returned zero signals. RC2 emitted ErrImageNeverPull and exit 2. K8sGPT also identified the unavailable image. Read [the raw timings](../evidence/competitors.json) as individual workflow costs. A saved snapshot excludes the cost of collection. A live query includes it.

| Tool | Input and mode | Observed time | Observation |
|---|---|---:|---|
| RADEA RC2 | Reduced Pod JSON, five CLI runs | 94.70 ms median | ErrImageNeverPull |
| K8sGPT 0.4.41 | Live Pod analyzer, five uncached runs, no explanation | 50.30 ms median | ProblemDetected, one unavailable image |
| HolmesGPT 0.50.0 | Same reduced JSON, one local inference | 26.29 s wall | Suggested an inspection command. No exact reason or remedy in that response. |
| RADEA RC2 | bad.yaml, five CLI runs | 105.52 ms median | Nine high findings |
| Trivy 0.77.0 | Same file, three local config runs | 513.11 ms median | Configuration findings returned. Rule sets differ. |

For the HolmesGPT trial a local llama.cpp b13885 server ran Qwen2.5-0.5B-Instruct Q4_K_M on CPU, with one step, no live cluster credentials and a prompt requesting the waiting reason and one remediation. This single response depends on the small model and prompt. It cannot establish a general tool ranking. No external inference service was used. Neither Robusta nor Komodor was benchmarked.

To repeat the live case use an isolated namespace named exercise and a disposable cluster. Create the fixture Pod with `kubectl -n exercise run unavailable --image=invalid.local/demo:absent --image-pull-policy=Never --restart=Never`. Wait for the waiting reason. Run `k8sgpt analyze --filter Pod --namespace exercise --output json --no-cache`. Compare `radea k8s-health examples/k8s/unavailable.json --fail-on-signal`. Run `trivy config --skip-check-update --format json examples/k8s/bad.yaml` with cached rules. See the [walkthrough](showcase.md) for the offline gate. Delete only the fixture namespace created for this test.
