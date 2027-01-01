"""Bounded, symlink-safe collection of the files a static review reads."""

import hashlib
import os
import sys
from dataclasses import dataclass
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".tox", ".mypy_cache"}
MAX_FILES = 500


@dataclass(frozen=True)
class Source:
    path: str
    text: str
    sha256: str
    lines: tuple[str, ...]

    def line(self, number: int | None) -> str:
        if number is None or not 1 <= number <= len(self.lines):
            return ""
        return self.lines[number - 1]

    def meta(self) -> dict:
        return {
            "path": self.path,
            "sha256": self.sha256,
            "lines": len(self.lines),
            "bytes": len(self.text.encode()),
        }


def _read(path: str, data: bytes) -> Source:
    text = data.decode("utf-8", errors="replace")
    return Source(path, text, hashlib.sha256(data).hexdigest(), tuple(text.splitlines()))


def collect(
    paths: tuple[str, ...] | list[str],
    *,
    suffixes: tuple[str, ...] = (),
    names: tuple[str, ...] = (),
    prefixes: tuple[str, ...] = (),
    max_bytes: int,
    max_total_bytes: int | None = None,
) -> tuple[list[Source], list[dict]]:
    """Return (sources, skipped). Explicit file arguments must be readable; walked files that
    are too large are skipped and reported rather than silently ignored."""
    sources: list[Source] = []
    skipped: list[dict] = []
    seen: set[str] = set()
    total_bytes = 0

    def matches(name: str) -> bool:
        lowered = name.lower()
        return lowered in names or lowered.endswith(suffixes) or lowered.startswith(prefixes)

    def take(path: Path, explicit: bool) -> None:
        nonlocal total_bytes
        key = str(path)
        if key in seen:
            return
        seen.add(key)
        if len(sources) >= MAX_FILES:
            skipped.append({"path": key, "reason": f"more than {MAX_FILES} files"})
            return
        if path.is_symlink():
            if explicit:
                raise ValueError("Explicit symlink inputs are unsupported")
            skipped.append({"path": key, "reason": "symlink not followed"})
            return
        if not path.is_file():
            raise ValueError(f"Not a regular file: {key}")
        with path.open("rb") as stream:
            data = stream.read(max_bytes + 1)
        if len(data) > max_bytes:
            if explicit:
                raise ValueError("Input must be a regular file within RADEA_MAX_INPUT_BYTES")
            skipped.append({"path": key, "reason": "larger than RADEA_MAX_INPUT_BYTES"})
            return
        if max_total_bytes is not None and total_bytes + len(data) > max_total_bytes:
            raise ValueError("Total input exceeds the collection byte limit")
        total_bytes += len(data)
        sources.append(_read(key, data))

    def walk_error(error: OSError) -> None:
        raise ValueError("Review directory could not be read") from error

    for raw in paths:
        if raw == "-":
            data = sys.stdin.buffer.read(max_bytes + 1)
            if len(data) > max_bytes:
                raise ValueError("Input must be within RADEA_MAX_INPUT_BYTES")
            if max_total_bytes is not None and total_bytes + len(data) > max_total_bytes:
                raise ValueError("Total input exceeds the collection byte limit")
            total_bytes += len(data)
            sources.append(_read("<stdin>", data))
            continue
        path = Path(raw)
        if path.is_symlink():
            raise ValueError("Explicit symlink inputs are unsupported")
        if path.is_dir():
            for root, dirs, files in os.walk(path, followlinks=False, onerror=walk_error):
                allowed = []
                for name in sorted(dirs):
                    if name in SKIP_DIRS:
                        continue
                    child = Path(root) / name
                    if child.is_symlink():
                        skipped.append({"path": str(child), "reason": "symlink not followed"})
                    else:
                        allowed.append(name)
                dirs[:] = allowed
                for name in sorted(files):
                    if matches(name):
                        take(Path(root) / name, explicit=False)
        else:
            take(path, explicit=True)
    return sources, skipped
