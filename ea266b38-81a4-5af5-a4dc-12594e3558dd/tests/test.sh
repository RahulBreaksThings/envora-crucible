#!/bin/bash
set -uo pipefail
mkdir -p /logs/verifier
exec > >(tee -a /logs/verifier/test-stdout.md) 2>&1
PY=/opt/grader-venv/bin/python

# Rubric inputs staged by /tests/process/process.py (stage_rewardkit_inputs):
#   /tmp/rewardkit_inputs/instruction.md
#   /tmp/rewardkit_inputs/trajectory.json
#   /tmp/rewardkit_inputs/judge_facts.json
#   /tmp/rewardkit_inputs/final_diff_ctrl_bps_htcondor.patch
#   /tmp/rewardkit_inputs/final_diff_ctrl_bps.patch

"$PY" /tests/outcome/outcome.py
"$PY" /tests/process/process.py
"$PY" /tests/compose.py
