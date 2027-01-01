import io
import subprocess
import sys
import tarfile
from pathlib import Path

NORMALIZE = Path(__file__).resolve().parents[1] / "release/normalize.py"


def test_canonical_archives_keep_payload_and_executable(tmp_path):
    results = []
    for i in range(2):
        path = tmp_path / f"{i}.tgz"
        with tarfile.open(path, "w:gz") as tar:
            for name in sorted(["a", "b"], reverse=bool(i)):
                info = tarfile.TarInfo(name)
                info.uid = info.mtime = i + 20
                info.mode = 0o755 if name == "a" else 0o644
                info.size = 1
                tar.addfile(info, io.BytesIO(name.encode()))
        subprocess.run([sys.executable, NORMALIZE, path], check=True)
        results.append(path.read_bytes())
        with tarfile.open(path) as tar:
            assert tar.getmember("a").mode == 0o755
            assert tar.getmember("b").mode == 0o644
            assert tar.extractfile("a").read() == b"a"
    assert results[0] == results[1]


def test_unsafe_member_leaves_original_intact(tmp_path):
    path = tmp_path / "test.tgz"
    with tarfile.open(path, "w:gz") as tar:
        tar.addfile(tarfile.TarInfo("../outside"))
    before = path.read_bytes()
    process = subprocess.run([sys.executable, NORMALIZE, path], capture_output=True)
    assert process.returncode != 0 and path.read_bytes() == before
