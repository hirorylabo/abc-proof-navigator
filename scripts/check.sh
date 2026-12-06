#!/usr/bin/env bash
# Lightweight checks for ABC Proof Navigator: records, Markdown links and the validator's tests.
# There is no Lean build here; Lean audits are run separately and stored as audit records.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate.py
python3 -m unittest discover -s tests
