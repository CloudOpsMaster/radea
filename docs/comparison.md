# Tool selection and evidence

The choice depends on where the evidence lives and who can act on it. These are documentation-based integration assessments. Only RADEA was benchmarked. Vendor costs, memory and relative speed remain unmeasured.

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
