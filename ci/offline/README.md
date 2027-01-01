# Prepared Linux runner

Place the verified, extracted bundle in /opt/radea on an isolated runner with CPython 3.11 and venv. Keep this directory read-only to jobs. Copy the appropriate example into the CI configuration maintained by a trusted operator. Adapt the runner or executor selector to the prepared host. The command is identical on all seven platforms. No Kubernetes, provider secrets, automated comments or infrastructure writes are required. Never run arbitrary external contributions on a persistent privileged runner.

Run `python release/adapter_checks.py` from a development environment to exercise the command against clean and unsafe Kubernetes fixtures. The harness verifies the literal command, substitutes the current distribution location, and checks that files in the checkout cannot shadow the analyzer. This is a local process test, not a hosted pipeline run. The Tekton task and Argo CD and Flux deployment templates are separate integration paths.
