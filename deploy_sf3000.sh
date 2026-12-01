#!/usr/bin/env bash
# Compatibility entry point. New code lives in deploy_device.sh.
set -euo pipefail
exec "$(dirname "$0")/deploy_device.sh" sf3000 "$@"
