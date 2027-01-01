# RADEA 1.0.0

This release includes offline configuration review, seven CI templates, Kubernetes image-state diagnostics and a [canary walkthrough](showcase.md). Reviews can now fail when linked directories prevent complete coverage.

## Install from GitHub

Download the wheel and SHA256SUMS from the [release](https://github.com/CloudOpsMaster/radea/releases/tag/v1.0.0). In a fresh directory containing both files, run the following on Linux with Python 3.11. Installation resolves dependencies from PyPI. The default analysis requires no model account.

```sh
grep ' radea-1.0.0-py3-none-any.whl$' SHA256SUMS | sha256sum -c - &&
python3.11 -m venv .venv &&
.venv/bin/python -m pip install ./radea-1.0.0-py3-none-any.whl &&
.venv/bin/radea --version
```

From a trusted source checkout run `./review /path/to/project`. Exit 2 means a blocking finding. Exit 1 indicates an incomplete review or invalid input.

## Scope and known limitations

The maintainer approved 1.0.0 with the outstanding checks in the [RC2 record](RC.md) accepted as limitations. The historical local candidate gate remains closed for automatic promotion. GitHub Actions builds and tests the Python distributions. The prior offline Linux bundle and image scans apply to RC2 only. No stable image or package registry publication is included.

Hosted execution of every CI template, native AMD64 lab replay, enforcement of Kubernetes network policies, managed cluster compatibility, independent full rebuild and exhaustive acceptance of all article claims remain unverified. Use the [technical register](article-review.md) to check coverage. Keep intentionally unsafe fixtures isolated.
