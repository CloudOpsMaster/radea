"""Exercise the sample reconciler through a local Kubernetes API double."""

import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "message", Path(__file__).parents[1] / "tools/k8s_message_controller.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


@pytest.fixture
def sample(tmp_path):
    controller = module.Controller(tmp_path / "unused", "sandbox", "team")
    item = {
        "apiVersion": "lab.radea.dev/v1",
        "kind": "Message",
        "metadata": dict(
            uid="a1", name="sample", namespace="team", generation=3, resourceVersion="7"
        ),
        "spec": {"text": "private fixture"},
    }
    return controller, item


def test_unknown_create_outcome_converges(sample, monkeypatch, capsys):
    controller, item = sample
    writes = []
    state = {}

    def request(*args, document=None):
        if args[:2] == ("get", module.RESOURCE):
            return json.dumps({"items": [item]})
        if args[0] == "get":
            return json.dumps(state) if state else ""
        writes.append(args[0])
        if args[0] == "create":
            state.update(document)
            raise subprocess.TimeoutExpired("private fixture", 1)
        if args[0] == "patch":
            patch = json.loads(args[-1])
            assert patch["metadata"]["resourceVersion"] == "7"
            item["status"] = patch["status"]
        if args[0] == "replace":
            state.update(document)

    monkeypatch.setattr(controller, "kubectl", request)
    assert controller.sync() == 1
    assert "private fixture" not in capsys.readouterr().out
    assert controller.sync() == 0
    assert item["status"] == {"observedGeneration": 3, "configMapName": "message-a1"}
    state["data"] = {"text": "drift", "other": "keep"}
    assert controller.sync() == controller.sync() == 0
    assert state["data"] == {"text": "private fixture", "other": "keep"}
    assert writes == ["create", "patch", "replace"]


@pytest.mark.parametrize("issue", ["parent", "child", "owner", "deleting", "deleting-child"])
def test_operator_preserves_ownership(sample, monkeypatch, issue):
    controller, item = sample
    if issue == "parent":
        item["metadata"]["namespace"] = "another"
    if issue == "deleting":
        item["metadata"]["deletionTimestamp"] = "2026-12-31T00:00:00Z"

    def request(*args, document=None):
        assert args[0] == "get" and issue not in ("parent", "deleting")
        ref = dict(
            uid="a1",
            controller=True,
            kind="Message",
            apiVersion=item["apiVersion"],
            name="wrong" if issue == "owner" else "sample",
        )
        meta = dict(
            namespace="other" if issue == "child" else "team",
            name="message-a1",
            ownerReferences=[ref],
        )
        if issue == "deleting-child":
            meta["deletionTimestamp"] = "2026-12-31T00:00:00Z"
        return json.dumps({"metadata": meta})

    monkeypatch.setattr(controller, "kubectl", request)
    if issue.startswith("deleting"):
        controller.reconcile(item)
    else:
        with pytest.raises(ValueError):
            controller.reconcile(item)
