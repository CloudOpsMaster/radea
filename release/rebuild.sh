#!/bin/sh
# Build twice from a clean index and compare the normalized products.
set -eu
cd "$(dirname "$0")/.."
export SOURCE_DATE_EPOCH=1798761600
stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
git diff --quiet || { echo "Stage all tracked changes before replay" >&2; exit 1; }
tree=$(git write-tree)
git archive "$tree" > "$stage/src.tar"
for pass in first second; do
  mkdir -p "$stage/$pass"
  tar xf "$stage/src.tar" -C "$stage/$pass"
  (
    cd "$stage/$pass"
    python -m build --no-isolation >"$stage/$pass.log" 2>&1 || { tail -20 "$stage/$pass.log"; exit 1; }
    helm package charts/radea -d dist >/dev/null
    python release/normalize.py dist/*.tar.gz dist/*.tgz
    twine check --strict dist/*.tar.gz dist/*.whl
  )
done
for file in "$stage/first/dist/"*; do
  name=$(basename "$file")
  cmp "$file" "$stage/second/dist/$name"
done
mkdir -p artifacts
cp "$stage/first/dist/"* artifacts/
python - <<'PY'
from pathlib import Path
import json, hashlib
paths = [p for p in Path('artifacts').glob('radea-*') if p.name.endswith(('.tar.gz','.tgz','.whl'))]
if len(paths)!=3:
    raise ValueError("Unexpected artifact count")
print(json.dumps({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},sort_keys=True))
PY
