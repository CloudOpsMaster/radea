"""Run a cold-process benchmark against the synthetic Kubernetes fixture."""

import json
import platform
import resource
import statistics
import subprocess
import time

samples = []
for _ in range(12):
    start = time.monotonic()
    process = subprocess.run(
        ["radea", "k8s-review", "examples/k8s/bad.yaml", "--output", "json"],
        capture_output=True,
        timeout=30,
        check=False,
    )
    elapsed = time.monotonic() - start
    if process.returncode != 2 or json.loads(process.stdout)["summary"]["by_severity"]["high"] != 9:
        raise RuntimeError("Unexpected gate result")
    samples.append(round(1000 * elapsed, 2))
peak = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
print(
    json.dumps(
        dict(
            host=platform.system() + " " + platform.machine(),
            python=platform.python_version(),
            samples_ms=samples,
            median_ms=statistics.median(samples),
            peak_child_rss_bytes=peak if platform.system() == "Darwin" else peak * 1024,
        ),
        indent=2,
    )
)
