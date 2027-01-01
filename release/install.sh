#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
dest=${1:?Supply a new absolute virtual environment path}
case "$dest" in /*) ;; *) exit 1;; esac
test ! -e "$dest"
python3 -I -m venv "$dest"
"$dest/bin/python" -I -m pip --isolated install --no-index --no-deps --only-binary=:all: --find-links artifacts/wheels --require-hashes -r requirements-runtime.lock
"$dest/bin/python" -I -m pip --isolated install --no-index --no-deps artifacts/radea-*.whl
"$dest/bin/python" -I -m pip check
"$dest/bin/radea" --version
