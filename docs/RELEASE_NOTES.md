# RADEA 1.0.0rc2

This candidate adds an isolated one-command reviewer, seven prepared-runner templates, a canary walkthrough and Kubernetes image-state diagnostics. The public command surface is additive. CI jobs that silently skipped linked directories can now fail due to incomplete coverage.

Start with `./review examples/docker` on a trusted checkout. The fixture intentionally exits 2. Run the [showcase](showcase.md), check the [technical register](article-review.md), and consult the [operating guide](RC.md) before enabling blocking reviews.

Release evidence describes local execution. Hosted CI, native AMD64 hardware, full acceptance of individual article claims, managed Kubernetes compatibility, third-party assurance and maintainer approval remain outstanding. No automated promotion or external publication of packages is included.
