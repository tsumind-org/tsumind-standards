#!/usr/bin/env bash
# Chạy bằng tsu-ci: nhận đúng một job theo cấu hình JIT rồi thoát.
set -euo pipefail
cd /srv/tsu-ci/chay/runner
ACTIONS_RUNNER_INPUT_JITCONFIG="$(cat ../jit)"
export ACTIONS_RUNNER_INPUT_JITCONFIG
rm -f ../jit
exec bin/Runner.Listener run
