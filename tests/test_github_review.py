import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def review(tmp_path, checks="auto", threshold="never"):
    return subprocess.run(
        [sys.executable, "-I", str(ROOT / "tools/github_review.py")],
        cwd=tmp_path,
        env=dict(
            os.environ,
            REVIEW_CHECKS=checks,
            REVIEW_THRESHOLD=threshold,
            GITHUB_STEP_SUMMARY=str(tmp_path / "summary.md"),
        ),
        capture_output=True,
        text=True,
        timeout=30,
    )


def test_action_defaults_and_summary(tmp_path):
    action = yaml.safe_load((ROOT / "action.yml").read_text())
    assert action["runs"]["using"] == "composite"
    assert action["inputs"]["fail-on"]["default"] == "never"
    assert action["inputs"]["checks"]["default"] == "auto"
    (tmp_path / "Dockerfile").write_text("FROM python:3.11-slim\n# private-marker\n")
    (tmp_path / "radea.py").write_text("raise RuntimeError('must not execute')")
    (tmp_path / ".pipeforge").mkdir()
    (tmp_path / ".pipeforge/Dockerfile").write_text("FROM busybox\n")
    result = review(tmp_path)
    assert result.returncode == 0, result.stderr
    summary = (tmp_path / "summary.md").read_text()
    assert "DF002" in summary and "Image runs as root" in summary
    assert "private-marker" not in summary and ".pipeforge" not in summary
    assert review(tmp_path, "docker", "high").returncode == 2
    assert review(tmp_path, "code", "high").returncode == 0


@pytest.mark.parametrize("checks,threshold", [("ci,bogus", "never"), ("docker", "hgh")])
def test_action_invalid_configuration(tmp_path, checks, threshold):
    assert review(tmp_path, checks, threshold).returncode == 1


def test_action_no_checkout_or_no_matching_files(tmp_path):
    assert review(tmp_path).returncode == 1
    (tmp_path / "README.md").write_text("Docs")
    assert review(tmp_path, "helm", "high").returncode == 1


def test_incomplete_blocking_review(tmp_path):
    (tmp_path / "clean.py").write_text("x = 42")
    (tmp_path / "link.py").symlink_to(tmp_path / "clean.py")
    result = review(tmp_path, "code", "high")
    assert result.returncode == 1 and "incomplete review" in result.stdout


def test_explicit_symlinks(tmp_path):
    from radea.static_review.files import collect

    target = tmp_path / "sample.py"
    target.write_text("x = 1")
    for name, source in (("file.py", target), ("folder", tmp_path)):
        path = tmp_path / name
        path.symlink_to(source)
        with pytest.raises(ValueError, match="symlink"):
            collect([str(path)], max_bytes=100)


def test_release_does_not_match_action_alias():
    import re

    workflow = (ROOT / ".github/workflows/release.yml").read_text()
    patterns = yaml.safe_load(workflow)[True]["push"]["tags"]
    version = re.search(r'^version = "(.*)"', (ROOT / "pyproject.toml").read_text(), re.M)[1]
    for tag, expected in (("v1", False), ("v1.0.0", True), ("v" + version, True)):
        assert any(re.fullmatch(p.replace(".", r"\."), tag) for p in patterns) == expected
    assert "Tag must match package version" in workflow
