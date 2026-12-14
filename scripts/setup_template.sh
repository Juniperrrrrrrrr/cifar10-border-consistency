#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if ! test -d .vendor/cvpr2026; then
  git clone --depth 1 --branch 'CVPR2026-v1(latex)' https://github.com/cvpr-org/author-kit.git .vendor/cvpr2026
fi
cp .vendor/cvpr2026/cvpr.sty .vendor/cvpr2026/ieeenat_fullname.bst paper/
