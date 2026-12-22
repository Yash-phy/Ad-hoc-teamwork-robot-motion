# Reproducibility and development environment

## Reference environment

The repository's continuous-integration workflow runs the automated test suite on:

- Ubuntu GitHub-hosted runner
- Python 3.11
- Dependencies installed from `requirements.txt`

The workflow is defined in [`.github/workflows/tests.yml`](../.github/workflows/tests.yml). It runs on pushes and pull requests targeting `main`, and can also be triggered manually.

## Dependencies

`requirements.txt` declares supported version ranges for NumPy, pandas, Matplotlib, and pytest. These are compatibility bounds, not exact version pins or a complete lockfile. A fresh installation may therefore resolve to newer compatible package versions over time.

For a controlled reproduction, record the exact versions installed in your environment:

```bash
python --version
python -m pip freeze
```

To capture them to a file:

```bash
python -m pip freeze > environment-freeze.txt
```

Keep environment-specific freezes separate from the general dependency specification unless the project deliberately adopts a tested lockfile.

## Setup and verification

From the repository root:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -v
```

The CI workflow is the clean-environment verification path. Local test results should be reported with the Python version and, when investigating discrepancies, the installed package versions.

## Reproducing experiments

Use the commands in the repository [README](../README.md). The main experiment scripts use fixed seeds and the paired analyses validate episode identity rather than relying on CSV row order.

Re-running an experiment overwrites its configured output CSV. Preserve a copy of previously analyzed result files before regenerating them if you need to retain an exact historical result set.

Fixed random seeds improve repeatability, but they do not guarantee bit-for-bit identical outputs across all Python, numerical-library, operating-system, or hardware versions. Treat the recorded CSV files and their associated code/configuration as the evidence for a reported result.
