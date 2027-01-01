# CLI reference

Generated from the candidate CLI. Use the installed command help to confirm defaults.

```text
Usage: radea [OPTIONS] COMMAND [ARGS]...

  RADEA — Reliable AI-Driven Engineering Automation.

  AI drafts. You decide. Every time.

Options:
  --version  Show the version and exit.
  --help     Show this message and exit.

Commands:
  canary-gate            Decide promote (0), rollback (2), or hold for...
  changelog              Draft a changelog and release notes from git...
  ci-diff                Compare job dependencies across two CI...
  ci-graph               Emit local CI job dependencies as JSON without...
  ci-observe             Aggregate CI failure signatures and emit...
  ci-review              Review GitHub Actions workflows and GitLab CI...
  ci-shadow              Compare JUnit outcomes collected from baseline...
  ci-timing              Compare feedback time, concurrency and cache...
  ci-translate           Draft a manual CI configuration from simple...
  code-review            Report mechanical Python code defects without...
  cost-report            Attribute billed cost by dimension or tag from a...
  crd-validate           Validate one CRD with the selected API server...
  cutover-plan           Validate a cutover runbook and simulate the...
  cutover-rehearse       Rehearse an HTTPRoute cutover on staging, then...
  debug                  Triage a failing CI/CD build log.
  dependency-review      Check package versions, registries and artifact...
  dockerfile-review      Review Dockerfiles for root users, mutable tags,...
  docs-answer            Find cited passages in local platform docs or...
  docs-backlog           Rank documentation gap categories by unanswered...
  doctor                 Inspect selected provider readiness without...
  dora-report            Calculate five delivery metrics from local...
  flag-evaluate          Evaluate a feature flag for a stable caller and...
  flag-experiment        Compare observed feature flag outcomes with a...
  flaky                  Find flaky and consistently failing tests across...
  gateway-rollout        Stage or evaluate a live Gateway rollout.
  gateway-route          Render a Gateway API HTTPRoute for two Services...
  gitops-sync            Reconcile a committed bundle of namespaced...
  helm-kustomize-diff    Build a trusted chart and Kustomize overlay and...
  helm-matrix            Compare local Helm renders across multiple...
  helm-review            Lint and render a local Helm chart, then review...
  iac-review             Review a Terraform file or plan.
  iam-simulation-review  Check saved AWS IAM policy simulation results...
  image-verify           Verify a detached image signature and its...
  k8s-capture            Collect Pod status, events, and optional logs...
  k8s-debug-plan         Prepare a restricted ephemeral-container patch...
  k8s-drift              Compare declared Kubernetes fields against a...
  k8s-health             Summarize Pod status signals from captured...
  k8s-review             Review rendered Kubernetes manifests and Helm...
  k8s-smoke              Wait for Deployment rollout readiness and test...
  k8s-workload-plan      Recommend a controller for explicitly declared...
  learn-readiness        Practice diagnosing and correcting a Kubernetes...
  manifest-diff          Compare two rendered Kubernetes YAML streams...
  metric-anomalies       Detect outliers in supplied metrics using a...
  migration-parity       Compare responses on a migration slice.
  migration-route        Preview a legacy or candidate route for a staged...
  migration-serve        Serve a local read-only migration facade with...
  mutation-suite         Run a trusted Python package test suite against...
  mutation-test          Run pytest on small mutations of a...
  pilot-report           Compare measured baseline time with assisted...
  policy-check           Deterministic plan gate.
  post-comment           Post a RADEA result JSON as a PR/MR comment.
  postmortem-review      Bind human incident decisions and action items...
  preview-env            Manage a PR-scoped Kubernetes preview with an...
  preview-pr             Reconcile a preview from same-repository GitHub...
  preview-sweep          Find or clean up expired namespaces owned by a...
  prompt-prepare         Prepare a versioned prompt packet from a team...
  rbac-access            Evaluate a Kubernetes resource request against...
  rebuild-check          Compare package, service, config hash and probe...
  repo-contract-check    Check exact contract revisions across...
  rightsize              Compare requests and limits with observed...
  rules                  List every deterministic rule with its severity...
  sbom-review            Match Grype or Trivy findings to a CycloneDX...
  secret-migration-plan  Review migration ownership, consumer readiness...
  service-scaffold       Create a local Python HTTP service starter for...
  shell-graph            Trace literal shell file references within a...
  shell-parity           Compare exit codes, stdout and stderr for the...
  shell-review           Lint shell source with ShellCheck and optionally...
  smoke                  Explicitly verify the selected authenticated...
  telemetry-capture      Collect minimal OTLP/HTTP JSON correlation...
  telemetry-review       Correlate spans, log records and metric...
  test-review            Find tests that cannot fail: no assertion,...
  test-scaffold          Generate pytest source from explicit input and...
  tf-drift               Report refresh drift from Terraform plan JSON...
  tf-plan-diff           Compare Terraform plans without printing...
  tf-review              Review Terraform source: open ingress, literal...
  threat-disposition     Record human dispositions against an exact...
  threat-review          Draft defensive STRIDE review items from...
  triage                 Compress incident logs into actionable insights.
  vuln-triage            Group and rank Grype or Trivy JSON reports by...
```

## canary-gate

```text
Usage: radea canary-gate [OPTIONS] MEASUREMENTS

  Decide promote (0), rollback (2), or hold for more observations (3).

Options:
  --min-requests INTEGER RANGE    [default: 100; 1<=x<=100000]
  --min-success-rate FLOAT RANGE  [default: 0.99; 0<=x<=1]
  --max-p95-ms FLOAT RANGE        [x>=0; required]
  --help                          Show this message and exit.
```

## changelog

```text
Usage: radea changelog [OPTIONS]

  Draft a changelog and release notes from git history, with a commit-hygiene
  report.

  Always a draft: a human approves it before it is published.

Options:
  --repo DIRECTORY          [default: .]
  --from TEXT               Start ref (exclusive), e.g. the last tag.
  --to TEXT                 End ref (inclusive).  [default: HEAD]
  --output [markdown|json]
  --help                    Show this message and exit.
```

## ci-diff

```text
Usage: radea ci-diff [OPTIONS] BEFORE AFTER

  Compare job dependencies across two CI configurations and emit JSON.

Options:
  --before-platform [auto|github|gitlab]
  --after-platform [auto|github|gitlab]
  --before-gitlab-root DIRECTORY
  --after-gitlab-root DIRECTORY
  --fail-on-change                Exit 2 on changes or unresolved topology.
  --help                          Show this message and exit.
```

## ci-graph

```text
Usage: radea ci-graph [OPTIONS] PIPELINE

  Emit local CI job dependencies as JSON without executing the pipeline.

Options:
  --platform [auto|github|gitlab]
  --gitlab-root DIRECTORY
  --help                          Show this message and exit.
```

## ci-observe

```text
Usage: radea ci-observe [OPTIONS] LOGS...

  Aggregate CI failure signatures and emit threshold transitions.

Options:
  --threshold INTEGER RANGE  [default: 3; 1<=x<=20000]
  --watch INTEGER RANGE      Poll log snapshots every N seconds.  [1<=x<=3600]
  --help                     Show this message and exit.
```

## ci-review

```text
Usage: radea ci-review [OPTIONS] PATHS...

  Review GitHub Actions workflows and GitLab CI files for supply-chain and
  secret risks.

  PATHS are files, directories (e.g. .github/workflows) or `-` for stdin.

Options:
  --output [text|json]            [default: text]
  --fail-on [high|medium|low|never]
                                  Exit 2 when a finding at or above this
                                  severity exists.  [default: high]
  --help                          Show this message and exit.
```

## ci-shadow

```text
Usage: radea ci-shadow [OPTIONS] BASELINE CANDIDATE

  Compare JUnit outcomes collected from baseline and candidate pipelines.

Options:
  --baseline-build FILE
  --candidate-build FILE
  --fail-on-change        Exit 2 on changed tests or artifacts.
  --help                  Show this message and exit.
```

## ci-timing

```text
Usage: radea ci-timing [OPTIONS] MEASUREMENTS

  Compare feedback time, concurrency and cache observations across CI runs.

Options:
  --help  Show this message and exit.
```

## ci-translate

```text
Usage: radea ci-translate [OPTIONS] SOURCE

  Draft a manual CI configuration from simple cross-platform shell jobs.

Options:
  --from-platform [github|gitlab]
  --image TEXT                    Digest-pinned GitLab runner image for GitHub
                                  source workflows.
  --help                          Show this message and exit.
```

## code-review

```text
Usage: radea code-review [OPTIONS] PATHS...

  Report mechanical Python code defects without executing the source.

Options:
  --baseline FILE                 Report findings on changed lines of one
                                  candidate file.
  --output [text|json]
  --fail-on [high|medium|low|never]
  --help                          Show this message and exit.
```

## cost-report

```text
Usage: radea cost-report [OPTIONS] EXPORT

  Attribute billed cost by dimension or tag from a local FOCUS CSV export.

Options:
  --by TEXT        FOCUS dimension column.
  --tag TEXT       Key to read from the JSON Tags column.
  --baseline FILE  Compare against a comparable earlier export.
  --help           Show this message and exit.
```

## crd-validate

```text
Usage: radea crd-validate [OPTIONS] SOURCE

  Validate one CRD with the selected API server using server-side dry-run.

Options:
  --kubeconfig FILE  [required]
  --context TEXT     [required]
  --help             Show this message and exit.
```

## cutover-plan

```text
Usage: radea cutover-plan [OPTIONS] SOURCE

  Validate a cutover runbook and simulate the rollback order.

Options:
  --fail-at TEXT  Simulate a failed verification at this step.
  --help          Show this message and exit.
```

## cutover-rehearse

```text
Usage: radea cutover-rehearse [OPTIONS]

  Rehearse an HTTPRoute cutover on staging, then restore and probe stable.

Options:
  --kubeconfig FILE           [required]
  --context TEXT              [required]
  --namespace TEXT            [required]
  --route TEXT                [required]
  --stable TEXT               [required]
  --candidate TEXT            [required]
  --rule-index INTEGER RANGE  [0<=x<=63]
  --origin TEXT               [required]
  --path TEXT                 [required]
  --stable-body TEXT          [required]
  --candidate-body TEXT       [required]
  --weight INTEGER RANGE      [default: 25, 50, 100; 1<=x<=100]
  --fail-at INTEGER RANGE     Inject a failure at this weight.  [1<=x<=100]
  --samples INTEGER RANGE     [default: 12; 3<=x<=120]
  --apply                     Explicitly allow temporary staging traffic
                              changes.
  --help                      Show this message and exit.
```

## debug

```text
Usage: radea debug [OPTIONS]

  Triage a failing CI/CD build log.

  Classifies the failure type and returns ranked probable causes, each with a
  concrete verification step. All output is AI DRAFT.

Options:
  --log PATH                  CI log file.  [required]
  --sanitize / --no-sanitize  Strip secrets before sending.  [default:
                              sanitize]
  --output [text|json]        [default: text]
  --local                     Use local Ollama model.
  --dry-run                   Sanitize and print the payload; skip the LLM
                              call.
  --help                      Show this message and exit.
```

## dependency-review

```text
Usage: radea dependency-review [OPTIONS] APPROVED CANDIDATE

  Check package versions, registries and artifact hashes against a trusted
  inventory.

Options:
  --fail-on-unapproved  Exit 2 on any approval mismatch.
  --help                Show this message and exit.
```

## dockerfile-review

```text
Usage: radea dockerfile-review [OPTIONS] PATHS...

  Review Dockerfiles for root users, mutable tags, baked-in secrets and build
  hygiene.

  PATHS are Dockerfiles, directories (Dockerfile, Dockerfile.*, *.dockerfile)
  or `-`.

Options:
  --output [text|json]            [default: text]
  --fail-on [high|medium|low|never]
                                  Exit 2 when a finding at or above this
                                  severity exists.  [default: high]
  --help                          Show this message and exit.
```

## docs-answer

```text
Usage: radea docs-answer [OPTIONS] QUESTION PATHS...

  Find cited passages in local platform docs or report no documented answer.

Options:
  --max-sources INTEGER RANGE  [default: 3; 1<=x<=10]
  --gap-log FILE
  --topic TEXT                 Category to count when documentation has no
                               match.
  --help                       Show this message and exit.
```

## docs-backlog

```text
Usage: radea docs-backlog [OPTIONS] LOG

  Rank documentation gap categories by unanswered requests.

Options:
  --help  Show this message and exit.
```

## doctor

```text
Usage: radea doctor [OPTIONS]

  Inspect selected provider readiness without network calls or credential
  output.

Options:
  --output [text|json]
  --help                Show this message and exit.
```

## dora-report

```text
Usage: radea dora-report [OPTIONS] EVENTS

  Calculate five delivery metrics from local production deployment events.

Options:
  --help  Show this message and exit.
```

## flag-evaluate

```text
Usage: radea flag-evaluate [OPTIONS] CONFIG FLAG

  Evaluate a feature flag for a stable caller and its trusted groups.

Options:
  --cohort TEXT  [required]
  --group TEXT
  --help         Show this message and exit.
```

## flag-experiment

```text
Usage: radea flag-experiment [OPTIONS] OBSERVATIONS

  Compare observed feature flag outcomes with a control variant.

Options:
  --control TEXT  [required]
  --help          Show this message and exit.
```

## flaky

```text
Usage: radea flaky [OPTIONS] JUNIT...

  Find flaky and consistently failing tests across several JUnit XML runs.

Options:
  --min-runs INTEGER RANGE        [default: 2; 2<=x<=1000]
  --output [text|json]            [default: text]
  --fail-on [high|medium|low|never]
                                  Exit 2 when a finding at or above this
                                  severity exists.  [default: high]
  --help                          Show this message and exit.
```

## gateway-rollout

```text
Usage: radea gateway-rollout [OPTIONS]

  Stage or evaluate a live Gateway rollout. Hold exits 3 and rollback exits 2.

Options:
  --kubeconfig FILE             [required]
  --context TEXT                [required]
  --namespace TEXT              [required]
  --route TEXT                  [required]
  --stable TEXT                 [required]
  --candidate TEXT              [required]
  --rule-index INTEGER RANGE    [default: 0; 0<=x<=63]
  --weight INTEGER RANGE        [0<=x<=100]
  --prometheus TEXT             Base URL of the Prometheus query API.
  --policy FILE
  --wait-seconds INTEGER RANGE  [default: 0; 0<=x<=3600]
  --apply                       Apply the decision to the HTTPRoute.
  --help                        Show this message and exit.
```

## gateway-route

```text
Usage: radea gateway-route [OPTIONS]

  Render a Gateway API HTTPRoute for two Services on a path prefix.

Options:
  --namespace TEXT          [required]
  --route TEXT              [required]
  --gateway TEXT            [required]
  --gateway-namespace TEXT
  --listener TEXT
  --hostname TEXT
  --shadow-reads            Mirror GET and HEAD to the candidate.
  --stable TEXT             [required]
  --candidate TEXT          [required]
  --port INTEGER RANGE      [default: 8080; 1<=x<=65535]
  --weight INTEGER RANGE    [default: 0; 0<=x<=100]
  --path-prefix TEXT        [default: /]
  --help                    Show this message and exit.
```

## gitops-sync

```text
Usage: radea gitops-sync [OPTIONS]

  Reconcile a committed bundle of namespaced Kubernetes resources.

Options:
  --repo DIRECTORY          [required]
  --ref TEXT                [default: HEAD]
  --manifest TEXT           [required]
  --remote TEXT             Fetch a branch from this configured Git remote
                            before each sync.
  --applyset TEXT           Opt in to alpha ApplySet pruning in the target
                            namespace.
  --kubeconfig FILE         [required]
  --context TEXT            [required]
  --namespace TEXT          [required]
  --interval INTEGER RANGE  Repeat sync every N seconds.  [2<=x<=3600]
  --force-conflicts         Take ownership of conflicting fields.
  --allow-deployments       Also apply trusted apps/v1 Deployments.
  --help                    Show this message and exit.
```

## helm-kustomize-diff

```text
Usage: radea helm-kustomize-diff [OPTIONS] CHART OVERLAY

  Build a trusted chart and Kustomize overlay and compare their manifests.

Options:
  --values TEXT     Local Helm override file, repeat in layer order.
  --fail-on-change
  --help            Show this message and exit.
```

## helm-matrix

```text
Usage: radea helm-matrix [OPTIONS] BEFORE AFTER

  Compare local Helm renders across multiple values sets.

Options:
  --values TEXT         Shared ENV=FILE override, repeat in layer order.
  --before-values TEXT  ENV=FILE applied only to the baseline.
  --after-values TEXT   ENV=FILE applied only to the candidate.
  --fail-on-change
  --help                Show this message and exit.
```

## helm-review

```text
Usage: radea helm-review [OPTIONS] CHART

  Lint and render a local Helm chart, then review its source and manifests.

Options:
  --values TEXT                   Local override file, repeat in layer order.
  --output [text|json]            [default: text]
  --fail-on [high|medium|low|never]
                                  Exit 2 when a finding at or above this
                                  severity exists.  [default: high]
  --help                          Show this message and exit.
```

## iac-review

```text
Usage: radea iac-review [OPTIONS]

  Review a Terraform file or plan.

  Flags over-permissive IAM and raises a warning on destroy/replace.

Options:
  --file PATH           Terraform file.
  --plan PATH           terraform plan JSON.
  --context PATH        Team conventions file.
  --output [text|json]  [default: text]
  --local               Use local Ollama model.
  --dry-run             Sanitize and print the payload; skip the LLM call.
  --help                Show this message and exit.
```

## iam-simulation-review

```text
Usage: radea iam-simulation-review [OPTIONS] SIMULATION EXPECTATIONS

  Check saved AWS IAM policy simulation results against expected permissions.

Options:
  --fail-on-mismatch  Exit 2 on unexpected or unknown decisions.
  --help              Show this message and exit.
```

## image-verify

```text
Usage: radea image-verify [OPTIONS] MANIFEST PAYLOAD SIGNATURE

  Verify a detached image signature and its repository and digest claims.

Options:
  --key FILE                  [required]
  --repository TEXT           [required]
  --admission-namespace TEXT  Emit the admission allowlist ConfigMap on
                              success.
  --help                      Show this message and exit.
```

## learn-readiness

```text
Usage: radea learn-readiness [OPTIONS] COMMAND [ARGS]...

  Practice diagnosing and correcting a Kubernetes readiness probe offline.

Options:
  --help  Show this message and exit.

Commands:
  check  Verify the submitted Deployment with RADEA's Kubernetes rules.
  hint   Explain readiness and present a teach-back question.
  start  Print the starter Deployment YAML for a read-only endpoint on...
```

## manifest-diff

```text
Usage: radea manifest-diff [OPTIONS] BEFORE AFTER

  Compare two rendered Kubernetes YAML streams without exposing field values.

Options:
  --output [text|json]
  --fail-on-change      Exit 2 when any resource changes.
  --help                Show this message and exit.
```

## metric-anomalies

```text
Usage: radea metric-anomalies [OPTIONS] SERIES

  Detect outliers in supplied metrics using a rolling median and MAD.

Options:
  --window INTEGER RANGE        [default: 10; 5<=x<=10000]
  --threshold FLOAT RANGE       [default: 3.5; 0.1<=x<=100]
  --relative-floor FLOAT RANGE  [default: 0.05; 0<=x<=1]
  --prometheus URL              Fetch readings for named Prometheus queries.
  --step INTEGER RANGE          Prometheus sample interval in seconds
                                (default: 60).  [1<=x<=3600]
  --watch INTEGER RANGE         Emit alert transitions every N seconds.
                                [1<=x<=3600]
  --fail-on-anomaly             Exit 2 when any metric is anomalous.
  --help                        Show this message and exit.
```

## migration-parity

```text
Usage: radea migration-parity [OPTIONS]

  Compare responses on a migration slice. Differences exit 2.

Options:
  --legacy TEXT     Legacy backend origin.  [required]
  --candidate TEXT  Candidate backend origin.  [required]
  --path TEXT       Read-only path to compare.  [required]
  --help            Show this message and exit.
```

## migration-route

```text
Usage: radea migration-route [OPTIONS] PLAN

  Preview a legacy or candidate route for a staged migration.

Options:
  --path TEXT    [required]
  --cohort TEXT  Stable caller or request group identifier.  [required]
  --help         Show this message and exit.
```

## migration-serve

```text
Usage: radea migration-serve [OPTIONS] PLAN

  Serve a local read-only migration facade with deterministic cohort routing.

Options:
  --port INTEGER RANGE            [default: 8080; 0<=x<=65535]
  --legacy-port INTEGER RANGE     [1<=x<=65535; required]
  --candidate-port INTEGER RANGE  [1<=x<=65535; required]
  --help                          Show this message and exit.
```

## mutation-suite

```text
Usage: radea mutation-suite [OPTIONS] ROOT

  Run a trusted Python package test suite against per-module mutations.

Options:
  --package TEXT               Package directory relative to root.  [required]
  --tests TEXT                 Test directory relative to root.  [required]
  --max-mutants INTEGER RANGE  [default: 20; 1<=x<=100]
  --timeout INTEGER RANGE      [default: 10; 1<=x<=120]
  --fail-on-survival
  --help                       Show this message and exit.
```

## mutation-test

```text
Usage: radea mutation-test [OPTIONS] MODULE TESTS

  Run pytest on small mutations of a self-contained trusted Python module.

Options:
  --max-mutants INTEGER RANGE  [default: 20; 1<=x<=100]
  --timeout INTEGER RANGE      [default: 10; 1<=x<=120]
  --fail-on-survival           Exit 2 on survival or incomplete coverage.
  --help                       Show this message and exit.
```

## pilot-report

```text
Usage: radea pilot-report [OPTIONS] CASES

  Compare measured baseline time with assisted execution, verification and
  rework.

Options:
  --help  Show this message and exit.
```

## policy-check

```text
Usage: radea policy-check [OPTIONS]

  Deterministic plan gate. Exit 2 means policy denied; no model is called.

Options:
  --plan FILE          [required]
  --allow-destruction  Explicit human exception for delete/replace.
  --help               Show this message and exit.
```

## post-comment

```text
Usage: radea post-comment [OPTIONS] RESULT_FILE

  Post a RADEA result JSON as a PR/MR comment.

  Auto-detects GitHub Actions or GitLab CI from environment variables. Falls
  back to printing the Markdown body when not running in CI.

  Required env vars:   GitHub: GITHUB_TOKEN, GITHUB_REPOSITORY   GitLab:
  GITLAB_TOKEN, CI_API_V4_URL, CI_PROJECT_ID

Options:
  --help  Show this message and exit.
```

## postmortem-review

```text
Usage: radea postmortem-review [OPTIONS] DRAFT DECISIONS

  Bind human incident decisions and action items to a specific triage draft.

Options:
  --help  Show this message and exit.
```

## preview-env

```text
Usage: radea preview-env [OPTIONS] COMMAND [ARGS]...

  Manage a PR-scoped Kubernetes preview with an explicit context.

Options:
  --project TEXT      [required]
  --pr INTEGER RANGE  [1<=x<=2147483647; required]
  --kubeconfig FILE   [required]
  --context TEXT      [required]
  --help              Show this message and exit.

Commands:
  down   Request deletion of the namespace owned by this preview.
  smoke  Check HTTP responses from the owned preview Service.
  up     Create or update the preview and wait for readiness.
```

## preview-pr

```text
Usage: radea preview-pr [OPTIONS] EVENT

  Reconcile a preview from same-repository GitHub pull request metadata.

Options:
  --repository TEXT     Expected trusted GitHub OWNER/REPO.  [required]
  --project TEXT        [required]
  --kubeconfig FILE     [required]
  --context TEXT        [required]
  --image TEXT          Trusted image for opening or updating a preview.
  --port INTEGER RANGE  [1<=x<=65535]
  --health TEXT
  --smoke FILE          Run trusted smoke cases after opening or updating a
                        preview.
  --help                Show this message and exit.
```

## preview-sweep

```text
Usage: radea preview-sweep [OPTIONS]

  Find or clean up expired namespaces owned by a preview project.

Options:
  --project TEXT                  [required]
  --kubeconfig FILE               [required]
  --context TEXT                  [required]
  --older-than-seconds INTEGER RANGE
                                  [1<=x<=31536000; required]
  --max-deletions INTEGER RANGE   [default: 25; 1<=x<=100]
  --interval INTEGER RANGE        Repeat every N seconds.  [2<=x<=3600]
  --apply                         Delete expired previews after checking
                                  ownership.
  --help                          Show this message and exit.
```

## prompt-prepare

```text
Usage: radea prompt-prepare [OPTIONS] LIBRARY CONTEXT

  Prepare a versioned prompt packet from a team library.

Options:
  --template TEXT  [required]
  --version TEXT   [required]
  --help           Show this message and exit.
```

## rbac-access

```text
Usage: radea rbac-access [OPTIONS] SNAPSHOT

  Evaluate a Kubernetes resource request against local RBAC objects.

Options:
  --user TEXT           [required]
  --group TEXT
  --verb TEXT           [required]
  --resource TEXT       [required]
  --api-group TEXT
  --namespace TEXT      Omit for cluster-wide resource requests.
  --resource-name TEXT
  --help                Show this message and exit.
```

## rebuild-check

```text
Usage: radea rebuild-check [OPTIONS] BASELINE REBUILT

  Compare package, service, config hash and probe inventories after a rebuild.

Options:
  --fail-on-change  Exit 2 on drift or missing categories.
  --help            Show this message and exit.
```

## repo-contract-check

```text
Usage: radea repo-contract-check [OPTIONS] MANIFESTS...

  Check exact contract revisions across repositories or monorepo modules.

Options:
  --fail-on-change  Exit 2 on missing or mismatched contracts.
  --help            Show this message and exit.
```

## rightsize

```text
Usage: radea rightsize [OPTIONS] USAGE...

  Compare requests and limits with observed p95/p99 usage and recommend new
  values.

  USAGE is a JSON list of {workload, container, cpu:{p95}, memory:{p99,max},
  requests, limits}. Recommendations are advice with their derivation shown;
  nothing is applied.

Options:
  --output [text|json]            [default: text]
  --fail-on [high|medium|low|never]
                                  Exit 2 when a finding at or above this
                                  severity exists.  [default: high]
  --help                          Show this message and exit.
```

## rules

```text
Usage: radea rules [OPTIONS]

  List every deterministic rule with its severity and the article it comes
  from.

Options:
  --output [text|json]  [default: text]
  --prefix TEXT         Only rules whose ID starts with this, e.g. K8S.
  --help                Show this message and exit.
```

## sbom-review

```text
Usage: radea sbom-review [OPTIONS] SBOM SCAN

  Match Grype or Trivy findings to a CycloneDX JSON SBOM.

Options:
  --runtime FILE  Correlate supplied runtime evidence for the exact SBOM.
  --help          Show this message and exit.
```

## secret-migration-plan

```text
Usage: radea secret-migration-plan [OPTIONS] INVENTORY

  Review migration ownership, consumer readiness and rotation using metadata.

Options:
  --require-ready  Exit 2 if a migration check remains pending.
  --help           Show this message and exit.
```

## service-scaffold

```text
Usage: radea service-scaffold [OPTIONS] DESTINATION

  Create a local Python HTTP service starter for review.

Options:
  --name TEXT        [required]
  --base-image TEXT  Python base image pinned by SHA-256.  [required]
  --owner TEXT       Generate a Backstage descriptor for this catalog group.
  --help             Show this message and exit.
```

## shell-graph

```text
Usage: radea shell-graph [OPTIONS] SCRIPT

  Trace literal shell file references within a repository using shfmt.

Options:
  --root DIRECTORY               [required]
  --shell [bash|posix|mksh|zsh]  [default: bash]
  --fail-on-partial
  --help                         Show this message and exit.
```

## shell-parity

```text
Usage: radea shell-parity [OPTIONS] BASELINE CANDIDATE CASES

  Compare exit codes, stdout and stderr for the same inputs.

Options:
  --shell [sh|bash]
  --execute          Run both trusted local scripts.
  --help             Show this message and exit.
```

## shell-review

```text
Usage: radea shell-review [OPTIONS] SCRIPT

  Lint shell source with ShellCheck and optionally compare diagnostics.

Options:
  --baseline FILE
  --shell [bash|sh|dash|ksh]
  --fail-on-new
  --help                      Show this message and exit.
```

## smoke

```text
Usage: radea smoke [OPTIONS]

  Explicitly verify the selected authenticated backend with one synthetic
  request.

Options:
  --live                Allow one synthetic inference request; provider
                        charges may apply.  [required]
  --output [text|json]
  --help                Show this message and exit.
```

## telemetry-capture

```text
Usage: radea telemetry-capture [OPTIONS] DESTINATION

  Collect minimal OTLP/HTTP JSON correlation fields on loopback.

Options:
  --port INTEGER RANGE  [default: 4318; 0<=x<=65535]
  --help                Show this message and exit.
```

## telemetry-review

```text
Usage: radea telemetry-review [OPTIONS] TRACES

  Correlate spans, log records and metric exemplars from local OTLP captures.

Options:
  --logs FILE
  --metrics FILE
  --help          Show this message and exit.
```

## test-review

```text
Usage: radea test-review [OPTIONS] PATHS...

  Find tests that cannot fail: no assertion, always-true assertions, empty or
  swallowing tests.

  PATHS are test files or directories (Python test_*.py / *_test.py, Java and
  Kotlin *Test).

Options:
  --output [text|json]            [default: text]
  --fail-on [high|medium|low|never]
                                  Exit 2 when a finding at or above this
                                  severity exists.  [default: high]
  --help                          Show this message and exit.
```

## test-scaffold

```text
Usage: radea test-scaffold [OPTIONS] SPECIFICATION

  Generate pytest source from explicit input and expected-output examples.

Options:
  --module TEXT    [required]
  --function TEXT  [required]
  --help           Show this message and exit.
```

## tf-drift

```text
Usage: radea tf-drift [OPTIONS] PLAN

  Report refresh drift from Terraform plan JSON without attribute values.

Options:
  --fail-on-drift  Exit 2 on drift or an incomplete plan.
  --help           Show this message and exit.
```

## tf-plan-diff

```text
Usage: radea tf-plan-diff [OPTIONS] BASELINE CANDIDATE

  Compare Terraform plans without printing attribute names or values.

Options:
  --fail-on-change  Exit 2 on differences or incomplete plans.
  --help            Show this message and exit.
```

## tf-review

```text
Usage: radea tf-review [OPTIONS] PATHS...

  Review Terraform source: open ingress, literal secrets, public or
  unencrypted data, unpinned providers and modules, and missing destroy guards
  (no model, no cloud access).

  PATHS are .tf files, directories or `-` for stdin. For plans use iac-review
  and policy-check.

Options:
  --output [text|json]            [default: text]
  --fail-on [high|medium|low|never]
                                  Exit 2 when a finding at or above this
                                  severity exists.  [default: high]
  --help                          Show this message and exit.
```

## threat-disposition

```text
Usage: radea threat-disposition [OPTIONS] DRAFT DECISIONS

  Record human dispositions against an exact threat review draft.

Options:
  --require-complete  Exit 2 if any finding is pending.
  --help              Show this message and exit.
```

## threat-review

```text
Usage: radea threat-review [OPTIONS] MODEL

  Draft defensive STRIDE review items from declared data flows and controls.

Options:
  --output [text|json]            [default: text]
  --fail-on [high|medium|low|never]
                                  Exit 2 when a finding at or above this
                                  severity exists.  [default: high]
  --help                          Show this message and exit.
```

## triage

```text
Usage: radea triage [OPTIONS]

  Compress incident logs into actionable insights.

  Summarizes supplied evidence into patterns and a draft timeline. Root causes
  remain hypotheses; historical baselines are not fetched.

Options:
  --logs PATH           Log file or directory.  [required]
  --metrics PATH        Metrics JSON.
  --baseline TEXT       Baseline window (e.g. 7d, 24h).  [default: 7d]
  --output [text|json]  [default: text]
  --local               Use local Ollama model.
  --dry-run             Sanitize and print the payload; skip the LLM call.
  --help                Show this message and exit.
```

## vuln-triage

```text
Usage: radea vuln-triage [OPTIONS] REPORTS...

  Group and rank Grype or Trivy JSON reports by package, fix availability and
  severity.

Options:
  --min-severity [critical|high|medium|low|negligible|unknown]
                                  Hide findings below this scanner severity
                                  (counted, never dropped silently).
                                  [default: medium]
  --output [text|json]            [default: text]
  --fail-on [high|medium|low|never]
                                  Exit 2 when a finding at or above this
                                  severity exists.  [default: high]
  --help                          Show this message and exit.
```
