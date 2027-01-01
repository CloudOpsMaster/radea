#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if command -v sha256sum >/dev/null; then sha256sum -c SHA256SUMS >/dev/null
else shasum -a 256 -c SHA256SUMS >/dev/null; fi
echo 'Manifest verified'
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
export RADEA_MODEL=offline RADEA_AUDIT_DIR="$tmp/audit" PYTHONNOUSERSITE=1
sh release/install.sh "$tmp/env"
export PATH="$tmp/env/bin:$PATH"
radea --version | grep -Fx "radea, version 1.0.0"
ci/linux/review.sh examples/k8s/good.yaml >"$tmp/good.json"
code=0
ci/linux/review.sh examples/k8s/bad.yaml >"$tmp/bad.json" || code=$?
test "$code" = 2
python -I -c 'import json,sys; a,b=[json.load(open(p))["summary"]["by_severity"]["high"] for p in sys.argv[1:]]; assert a==0 and b>0; print("High findings",a,b)' "$tmp/good.json" "$tmp/bad.json"
python tools/run_demo.py --output-dir "$tmp/demo"
grep -F '38/38' "$tmp/demo/SUMMARY.md"
