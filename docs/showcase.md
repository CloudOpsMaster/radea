# From a broken build to a rollout decision

**Three-minute walkthrough · synthetic data · no credentials or cluster required**

A deployment has passed its build. Should the release engineer increase traffic? Start from the [operator guide](RC.md) and activate the installed environment. Open [the interactive exhibit](showcase.html) locally in a browser. GitHub displays the HTML source, so the decision table below also works directly in a repository.

```mermaid
flowchart LR
 A[Failed build] --> B[Inspect evidence]
 B --> C{Change allowed?}
 C -->|No| D[Block destructive plan]
 C -->|Yes| E{Canary evidence}
 E -->|Insufficient| F[Hold]
 E -->|Failures| G[Recommend rollback]
 E -->|Healthy| H[Recommend promotion]
 G --> I[Human review]
 H --> I
```

### 1. Reproduce the investigation

```sh
RADEA_MODEL=offline python tools/run_demo.py --output-dir ./release-rehearsal
```

Open the generated SUMMARY.md. Ask someone to find the original line supporting the first diagnosis. Compare cases 05 and 06 to see why a draft cannot authorize a destructive Terraform change.

### 2. Choose a traffic decision

| Recorded case | Requests | Successful | Decision | Next operator action |
|---|---:|---:|---|---|
| [17](../evidence/demo/reports/17-canary-hold.json) | 1 | 1 | Hold | Wait for four more observations |
| [18](../evidence/demo/reports/18-canary-rollback.json) | 5 | 0 | Rollback | Inspect failures and confirm an available prior revision |
| [16](../evidence/demo/reports/16-canary-promote.json) | 5 | 5 | Promote | Check latency and obtain approval |

### 3. Check the diagnosis against a real symptom

```sh
radea k8s-health examples/k8s/unavailable.json --fail-on-signal
```

The expected exit is 2. The image is absent on the node and the pull policy forbids fetching it. Confirm the intended image and preload strategy before making any change. This fixture contains selected fields from a local Minikube test. The command only reads JSON.

### 4. Hand off the decision

Show report 23. Record who owns the next step and what would change the recommendation. No infrastructure change occurs during this presentation. Use a fresh output directory for the next rehearsal.
