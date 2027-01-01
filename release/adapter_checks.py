"""Run the literal gate from each template locally without running untrusted job code."""

import json
import os
import subprocess
import tempfile
from pathlib import Path

import yaml

root = Path(__file__).resolve().parents[1]
directory = root / "ci/offline"
command = "/opt/radea/review ."


def read(name):
    return yaml.safe_load((directory / name).read_text())


jobs = {
    "gitlab": read("gitlab.yml")["radea"]["script"][0],
    "github": read("github.yml")["jobs"]["review"]["steps"][-1]["run"],
    "azure": read("azure.yml")["steps"][0]["script"],
    "bitbucket": read("bitbucket.yml")["pipelines"]["default"][0]["step"]["script"][0],
    "circleci": read("circleci.yml")["jobs"]["review"]["steps"][-1]["run"],
}
for file in ["Jenkinsfile", "teamcity.kts"]:
    if (directory / file).read_text().count(command) != 1:
        raise ValueError(file)
    jobs[file] = command
with tempfile.TemporaryDirectory() as workspace:
    target = Path(workspace)
    marker = target / "executed"
    (target / "radea.py").write_text("open('executed', 'w').close()")
    (target / "sitecustomize.py").write_text("open('executed', 'w').close()")
    summary = target / "untrusted-summary"
    for platform, step in jobs.items():
        if step != command:
            raise ValueError("Unrecognized command")
        exits = []
        for fixture, expected in [("good", 0), ("bad", 2)]:
            manifest = root / f"examples/k8s/{fixture}.yaml"
            (target / "deploy.yaml").write_bytes(manifest.read_bytes())
            p = subprocess.run(
                [str(root / "review"), "."],
                cwd=target,
                capture_output=True,
                timeout=90,
                env={
                    "PATH": os.environ["PATH"],
                    "HOME": workspace,
                    "PYTHONPATH": workspace,
                    "GITHUB_STEP_SUMMARY": str(summary),
                },
            )
            if (
                p.returncode != expected
                or marker.exists()
                or summary.exists()
                or b"RADEA review" not in p.stdout
            ):
                raise RuntimeError(f"{platform} {fixture} returned {p.returncode}")
            exits.append(p.returncode)
        print(json.dumps(dict(template=platform, local_exits=exits, hosted=False)), flush=True)
