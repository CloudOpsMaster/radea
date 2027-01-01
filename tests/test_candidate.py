import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

from radea.cli import main

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    "reason", ["ErrImageNeverPull", "InvalidImageName", "CreateContainerError"]
)
def test_waiting_reason_without_raw_event(reason, tmp_path):
    data = json.loads((ROOT / "examples/k8s/unavailable.json").read_text())
    waiting = data["status"]["containerStatuses"][0]["state"]["waiting"]
    waiting.update(reason=reason, message="sensitive-marker")
    snapshot = tmp_path / "pod.json"
    snapshot.write_text(json.dumps(data))
    result = CliRunner().invoke(main, ["k8s-health", str(snapshot), "--fail-on-signal"])
    assert result.exit_code == 2
    assert "sensitive-marker" not in result.output
    assert json.loads(result.output)["pods"][0]["signals"][0]["reason"] == reason


def test_nested_directory_link_cannot_produce_clean_gate(tmp_path):
    (tmp_path / "ok.py").write_text("value = 1")
    (tmp_path / "other").symlink_to(tmp_path, target_is_directory=True)
    p = subprocess.run(
        [sys.executable, "-I", str(ROOT / "tools/github_review.py")],
        cwd=tmp_path,
        env=dict(os.environ, REVIEW_CHECKS="code", REVIEW_THRESHOLD="high"),
        capture_output=True,
        timeout=20,
    )
    assert p.returncode == 1 and b"incomplete review" in p.stdout
