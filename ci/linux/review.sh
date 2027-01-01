#!/bin/sh
# Use a trusted installation. Never source scripts from the checkout under review.
set -eu
export RADEA_MODEL=offline PYTHONNOUSERSITE=1
input=${1:-.}
case "$input" in -*) echo "Use a file or directory path" >&2; exit 1;; esac
exec radea k8s-review --output json --fail-on high -- "$input"
