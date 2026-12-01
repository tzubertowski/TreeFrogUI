#!/usr/bin/env bash
# Main compatibility name for the parameterized guarded deployer.
set -euo pipefail
exec "$(dirname "$0")/deploy_device.sh" "$@"
