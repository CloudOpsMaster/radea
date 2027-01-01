# Engineering lab workbook

Select a case from [the matrix](../docs/traceability.md). Use a disposable environment with Python 3.11, Git, Helm, kubectl, shfmt and a POSIX shell. Development dependencies require a download. Run the following at the distribution root.

```sh
python3.11 -m venv .lab
. .lab/bin/activate
python -m pip install --require-hashes --no-deps -r requirements-ci.lock
python -m pip install --no-index --no-deps artifacts/*.whl
python -m pip check
export RADEA_MODEL=offline
python -m pytest -q -rs
```

Each numbered file runs a particular test function from the distribution. Read the assertions for the exact expected values. The controller, autoscaling and organizational exercises use representative contracts or local fixtures. They do not establish live behavior of an external controller or an organizational outcome. No production access is needed. Some labs run local processes and loopback servers. Run only the trusted fixtures. Use the [demo](../docs/demo.md) for the operator-facing CLI path. Deactivate and discard the lab virtual environment when done.
