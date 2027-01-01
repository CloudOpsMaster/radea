"""Build a local Docker archive from a crane pull, without a registry write."""

import gzip
import hashlib
import io
import json
import sys
import tarfile
import tempfile
from pathlib import Path
from subprocess import run

arch, base = sys.argv[1:]
platform = {"amd64": "x86_64", "arm64": "aarch64"}[arch]
out = Path("artifacts")
(wheel,) = out.glob("radea-*.whl")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


with tempfile.TemporaryDirectory() as tmp:
    site = Path(tmp) / "site"
    args = [
        sys.executable,
        "-m",
        "pip",
        "install",
        "--target",
        str(site),
        "--platform",
        "musllinux_1_2_" + platform,
        "--python-version",
        "313",
        "--abi",
        "cp313",
        "--only-binary=:all:",
        "--no-index",
        "--no-compile",
        "--no-deps",
        "--find-links",
        "artifacts/wheels",
    ]
    run(args + ["--require-hashes", "-r", "requirements-runtime.lock"], check=True)
    run(args + [str(wheel)], check=True)
    stream = io.BytesIO()
    with tarfile.open(fileobj=stream, mode="w") as layer:
        with tarfile.open(out / "patches" / f"{arch}.tar.gz") as patch:
            for member in patch:
                if member.name.startswith("/") or ".." in Path(member.name).parts:
                    raise ValueError("Unsafe patch path")
                if member.isfile() or member.issym() or member.islnk():
                    member.mtime = 0
                    layer.addfile(member, patch.extractfile(member) if member.isfile() else None)
        for target in (
            "bin/pip",
            "bin/pip3",
            "bin/pip3.13",
            "lib/python3.13/ensurepip",
            "lib/python3.13/site-packages/pip",
            "lib/python3.13/site-packages/pip-26.2.2.dist-info",
        ):
            path = Path("usr/local") / target
            layer.addfile(tarfile.TarInfo(str(path.with_name(".wh." + path.name))))
        for p in sorted(site.rglob("*")):
            if not p.is_file() or p.relative_to(site).parts[0] == "bin":
                continue
            data = p.read_bytes()
            info = tarfile.TarInfo("opt/radea/" + str(p.relative_to(site)))
            info.size = len(data)
            layer.addfile(info, io.BytesIO(data))
    raw = stream.getvalue()
with tarfile.open(base) as src, tarfile.open(out / f"radea-{arch}.tar", "w") as dst:
    (manifest,) = json.load(src.extractfile("manifest.json"))
    cfg = json.load(src.extractfile(manifest["Config"]))
    if cfg["architecture"] != arch or cfg["os"] != "linux":
        raise ValueError("Wrong base platform")
    for path in manifest["Layers"]:
        dst.addfile(src.getmember(path), src.extractfile(path))
    cfg["rootfs"]["diff_ids"].append("sha256:" + digest(raw))
    cfg["history"].append({"created_by": "RADEA locked wheel installation"})
    c = cfg["config"]
    c.update(
        User="65532:65532",
        WorkingDir="/tmp",  # nosec B108 - image working directory, no host file creation
        Entrypoint=["python", "-B", "-s", "-P", "-c", "from radea.cli import main;main()"],
        Cmd=["--help"],
    )
    c["Env"] += ["PYTHONPATH=/opt/radea", "HOME=/tmp", "RADEA_MODEL=offline"]
    packed = gzip.compress(raw, mtime=0)
    manifest["Layers"].append(digest(packed) + ".tar.gz")
    manifest["Config"] = digest(encode(cfg)) + ".json"
    manifest["RepoTags"] = ["radea:1.0.0rc1"]
    manifest.pop("LayerSources", None)
    for name, data in [
        (manifest["Layers"][-1], packed),
        (manifest["Config"], encode(cfg)),
        ("manifest.json", encode([manifest])),
    ]:
        entry = tarfile.TarInfo(name)
        entry.size = len(data)
        dst.addfile(entry, io.BytesIO(data))
