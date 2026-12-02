#!/bin/bash
set -euo pipefail

WORKSPACE_ROOT="${WORKSPACE_ROOT:-/workspace}"
REPO_DIR="ctrl_bps_htcondor"   # relative to WORKSPACE_ROOT
cd "$WORKSPACE_ROOT/$REPO_DIR" || { echo "target repo missing: $REPO_DIR"; exit 1; }

echo "Applying oracle fix patch..."
patch -p1 -F0 --no-backup-if-mismatch -i /solution/fix.patch
echo "Oracle patch applied."
