"""Time a local CLI workload, including expected input failures and recovery."""

import concurrent.futures
import json
import statistics
import subprocess
import time


def job(i):
    t = time.monotonic()
    kind = ["good", "bad", "missing", "good"][i % 4]
    p = subprocess.run(
        ["radea", "k8s-review", f"examples/k8s/{kind}.yaml", "--output", "json"],
        capture_output=True,
        timeout=45,
    )
    assert p.returncode == [0, 2, 1, 0][i % 4], (i, p.returncode)
    if kind != "missing":
        assert json.loads(p.stdout)["summary"]["by_severity"]["high"] == (9 if kind == "bad" else 0)
    return round(1000 * (time.monotonic() - t), 1)


t = time.monotonic()
with concurrent.futures.ThreadPoolExecutor(6) as pool:
    times = list(pool.map(job, range(120)))
d = dict(
    workers=6,
    requests=len(times),
    successful_controls=60,
    blocked_fixtures=30,
    missing_file_errors=30,
    unexpected=0,
    median_ms=statistics.median(times),
    p95_ms=sorted(times)[113],
    elapsed_s=round(time.monotonic() - t, 2),
    samples_ms=times,
)
print(json.dumps(d, indent=2))
