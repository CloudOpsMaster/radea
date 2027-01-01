# RADEA Demo

Track: **full** · Offline engine · Synthetic fixtures

**38/38 recorded scenarios verified.**

| Scenario | Verification | What RADEA found |
| --- | --- | --- |
| 01 build draft | Verified | Dependency drift is a candidate cause. Review the cited build evidence. |
| 02 ci log signals | Verified | At least one category crossed the log anomaly threshold. |
| 03 ci graph | Verified | The GitHub workflow yields a graph of its jobs and dependencies. |
| 04 terraform draft | Verified | The deletion plan produces a draft for human review. |
| 05 terraform deny | Verified (expected exit 2) | The policy gate blocks a plan with destructive actions. |
| 06 terraform allow | Verified | The policy gate allows a plan with no changes. |
| 07 terraform parity | Verified | Comparing the plan with itself passes with no missing data or changes. |
| 08 incident draft | Verified | The draft cites validated evidence. The incident cause needs review. |
| 09 metric anomaly | Verified (expected exit 2) | The metric gate flags p95 latency rising from 100 to 150. |
| 23 incident handoff | Verified | A human review is recorded. The cause stays unknown. |
| 24 telemetry correlation | Verified | One trace links an error log and a metric exemplar. |
| 10 kubernetes | Verified (expected exit 2) | Kubernetes findings reach the severity threshold and block the gate. |
| 11 dockerfile | Verified (expected exit 2) | Dockerfile findings reach the severity threshold and block the gate. |
| 12 ci security | Verified (expected exit 2) | Workflow findings reach the severity threshold and block the gate. |
| 13 terraform static | Verified (expected exit 2) | Terraform source findings block the gate. |
| 14 test quality | Verified (expected exit 2) | Tests with no meaningful assertions trigger the quality gate. |
| 15 kubernetes good | Verified | The Kubernetes fixture passes the high-severity threshold. |
| 16 canary promote | Verified | Five successful requests at 42 ms meet the thresholds. |
| 17 canary hold | Verified (expected exit 3) | One request falls short of the minimum of five. Wait for more samples. |
| 18 canary rollback | Verified (expected exit 2) | All five requests fail. The gate returns a rollback decision. |
| 25 ci shadow | Verified (expected exit 2) | The checkout test fails on the candidate. The baseline passed. |
| 19 contract gate | Verified (expected exit 2) | The consumer requires orders/http v1 and the provider offers v2. |
| 20 pilot | Verified | The synthetic pilot saves six minutes after verification and rework. |
| 21 feature flag | Verified | The cohort receives the new checkout variant. |
| 22 cost allocation | Verified | The billing fixture totals USD 12.50 when grouped by service. |
| 26 package provenance | Verified (expected exit 2) | The proposed package registry differs from the approved registry. |
| 27 rbac staging grant | Verified | The staging account can read pod status in the snapshot. |
| 28 rbac production snapshot | Verified | The same snapshot contains no matching grant for production. |
| 29 iam expectation met | Verified | The exported AWS IAM simulation matches the expected S3 read grant. |
| 30 iam missing context | Verified (expected exit 2) | A missing principal tag blocks the IAM verification gate. |
| 31 secret migration pending | Verified (expected exit 2) | The gate blocks while the worker is unverified. |
| 32 secret migration ready | Verified | Both consumers and all required migration checks are recorded. |
| 33 rebuild matches | Verified | The rebuilt system matches the reference inventory. |
| 34 rebuild config drift | Verified (expected exit 2) | The app.conf hash changed. Inspect that file before rollout. |
| 35 cutover draft | Verified | The draft lists preparation, traffic switch and observation. |
| 36 cutover rollback rehearsal | Verified | The rehearsal reverses the switch, then preparation. |
| 37 gitlab to github | Verified | The draft keeps verification dependent on build and lint independent. |
| 38 ci dependencies preserved | Verified | The CI dependency graph matches across platforms. |

<details>
<summary>Exit codes and JSON report filenames</summary>

| Report in the artifact | Actual exit | Expected exit |
| --- | ---: | ---: |
| `01-build-draft.json` | 0 | 0 |
| `02-ci-log-signals.json` | 0 | 0 |
| `03-ci-graph.json` | 0 | 0 |
| `04-terraform-draft.json` | 0 | 0 |
| `05-terraform-deny.json` | 2 | 2 |
| `06-terraform-allow.json` | 0 | 0 |
| `07-terraform-parity.json` | 0 | 0 |
| `08-incident-draft.json` | 0 | 0 |
| `09-metric-anomaly.json` | 2 | 2 |
| `23-incident-handoff.json` | 0 | 0 |
| `24-telemetry-correlation.json` | 0 | 0 |
| `10-kubernetes.json` | 2 | 2 |
| `11-dockerfile.json` | 2 | 2 |
| `12-ci-security.json` | 2 | 2 |
| `13-terraform-static.json` | 2 | 2 |
| `14-test-quality.json` | 2 | 2 |
| `15-kubernetes-good.json` | 0 | 0 |
| `16-canary-promote.json` | 0 | 0 |
| `17-canary-hold.json` | 3 | 3 |
| `18-canary-rollback.json` | 2 | 2 |
| `25-ci-shadow.json` | 2 | 2 |
| `19-contract-gate.json` | 2 | 2 |
| `20-pilot.json` | 0 | 0 |
| `21-feature-flag.json` | 0 | 0 |
| `22-cost-allocation.json` | 0 | 0 |
| `26-package-provenance.json` | 2 | 2 |
| `27-rbac-staging-grant.json` | 0 | 0 |
| `28-rbac-production-snapshot.json` | 0 | 0 |
| `29-iam-expectation-met.json` | 0 | 0 |
| `30-iam-missing-context.json` | 2 | 2 |
| `31-secret-migration-pending.json` | 2 | 2 |
| `32-secret-migration-ready.json` | 0 | 0 |
| `33-rebuild-matches.json` | 0 | 0 |
| `34-rebuild-config-drift.json` | 2 | 2 |
| `35-cutover-draft.json` | 0 | 0 |
| `36-cutover-rollback-rehearsal.json` | 0 | 0 |
| `37-gitlab-to-github.json` | 0 | 0 |
| `38-ci-dependencies-preserved.json` | 0 | 0 |

</details>

Download the run artifact for the JSON reports, inputs and replay commands.
