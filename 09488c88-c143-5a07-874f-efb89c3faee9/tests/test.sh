#!/bin/bash
set -uo pipefail
mkdir -p /logs/verifier
exec > >(tee -a /logs/verifier/test-stdout.md) 2>&1
PY=/opt/grader-venv/bin/python

"$PY" /tests/outcome/outcome.py
"$PY" /tests/process/process.py
"$PY" /tests/compose.py
