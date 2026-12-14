#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if ! test -d .vendor/aris; then
  git clone https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep.git .vendor/aris
fi
git -C .vendor/aris checkout 676f77f0b4bb0d6e76a9188517f550d60fe4b1e6
bash .vendor/aris/tools/install_aris_codex.sh . --quiet --all
