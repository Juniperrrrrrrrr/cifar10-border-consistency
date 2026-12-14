#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p tmp/paper-render
rm -f tmp/paper-render/page-*.png
pdftoppm -png -r 120 paper/main.pdf tmp/paper-render/page
python - <<'PYRENDER'
from pathlib import Path
for page in Path('tmp/paper-render').glob('page-*.png'):
    target=page.with_name(f"page-{int(page.stem.split('-')[-1]):02d}.png")
    if page!=target:page.rename(target)
PYRENDER
pdfinfo paper/main.pdf > tmp/paper-render/pdfinfo.txt
