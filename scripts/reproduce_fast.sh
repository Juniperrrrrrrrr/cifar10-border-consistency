#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python tests/reference_check.py
python -m pytest -q tests
MPLCONFIGDIR="${TMPDIR:-/tmp}/border-consistency-mpl" python -m src.analyze --predictions results/predictions --output results/rebuilt
python scripts/posthoc_diagnostics.py --output results/rebuilt/posthoc_direction_magnitude.csv
python - <<'PY'
from pathlib import Path
import pandas as pd
for name in ['summary.csv','group_summary.csv','paired_deltas.csv','paired_summary.csv','by_magnitude.csv','by_direction.csv','paired_by_magnitude.csv','paired_by_direction.csv','posthoc_direction_magnitude.csv']:
 a=pd.read_csv(Path('results')/name);b=pd.read_csv(Path('results/rebuilt')/name)
 pd.testing.assert_frame_equal(a,b,check_exact=False,rtol=1e-8,atol=1e-8)
print('All saved-prediction tables and costs reproduced.')
PY
