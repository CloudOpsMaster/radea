"""Export tracked files plus explicitly selected release evidence and artifacts."""

import gzip
import hashlib
import io
import subprocess
import tarfile
from pathlib import Path

out = Path("../radea-1.0.0-linux.tar.gz")
files = set(subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")[:-1])
for folder in ("artifacts", "evidence"):
    files.update(str(p) for p in Path(folder).rglob("*") if p.is_file())
if not Path("artifacts/radea-1.0.0-py3-none-any.whl").is_file() or any(
    "rc2" in name or "-rc.2" in name for name in files if name.startswith("artifacts/")
):
    raise ValueError("Rebuild the 1.0.0 artifacts in a clean directory before bundling")
manifest = []
with out.open("wb") as handle, gzip.GzipFile(filename="", fileobj=handle, mode="wb", mtime=0) as z:
    with tarfile.open(fileobj=z, mode="w|") as tar:
        for name in sorted(files) + ["SHA256SUMS"]:
            path = Path(name)
            if name.endswith((".uk.md", ".DS_Store", ".pyc", "audit.jsonl")):
                continue
            if path.is_symlink() or any(x in path.parts for x in (".env", ".venv", ".git")):
                raise ValueError(name)
            if name == "SHA256SUMS":
                data = "".join(manifest).encode()
            else:
                data = path.read_bytes()
                manifest.append(f"{hashlib.sha256(data).hexdigest()}  {name}\n")
            info = tarfile.TarInfo("radea-1.0.0/" + name)
            info.mode = 0o755 if name != "SHA256SUMS" and path.stat().st_mode & 0o111 else 0o644
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
print(len(manifest), "files", hashlib.sha256(out.read_bytes()).hexdigest())
