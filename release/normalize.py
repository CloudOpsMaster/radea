"""Canonical tar metadata for locally built source and chart distributions."""

import gzip
import os
import tarfile
import tempfile
from pathlib import Path


def normalize(path: Path) -> None:
    epoch = int(os.environ.get("SOURCE_DATE_EPOCH", "1798761600"))
    with tempfile.TemporaryDirectory(dir=path.parent) as directory:
        target = Path(directory) / path.name
        with tarfile.open(path, "r:gz") as archive, target.open("wb") as stream:
            with gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=epoch) as zipped:
                with tarfile.open(fileobj=zipped, mode="w|") as result:
                    seen = set()
                    for member in sorted(archive, key=lambda item: item.name):
                        name = Path(member.name)
                        if name.is_absolute() or ".." in name.parts or name in seen:
                            raise ValueError("Invalid or duplicate member")
                        if not (member.isdir() or member.isfile()):
                            raise ValueError("Only regular files and directories are allowed")
                        seen.add(name)
                        content = archive.extractfile(member) if member.isfile() else None
                        info = tarfile.TarInfo(member.name)
                        info.type = member.type
                        info.size = member.size
                        info.mtime = epoch
                        info.mode = 0o755 if member.isdir() or member.mode & 0o111 else 0o644
                        result.addfile(info, content)
        target.replace(path)


if __name__ == "__main__":
    import sys

    for filename in sys.argv[1:]:
        normalize(Path(filename))
