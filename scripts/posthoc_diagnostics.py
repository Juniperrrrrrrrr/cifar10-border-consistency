#!/usr/bin/env python3
"""Rebuild the complete post-hoc direction x magnitude paired table.

Reads saved predictions only; performs no inference, training, model selection,
case selection, or hyperparameter adjustment. The locked primary protocol and
preregistered marginal summaries remain unchanged.

Run from any directory:
    python scripts/posthoc_diagnostics.py
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SEEDS = (17, 29, 43)
METRICS = ("both_correct_accuracy", "disagreement_rate", "same_wrong_rate",
           "accuracy_B", "accuracy_R", "accuracy_E")
STATUS = "post-hoc descriptive; no model or hyperparameter selection; locked primary protocol unchanged"
SHIFTS = {(d, 0) for d in (-4, -2, -1, 1, 2, 4)} | {(0, d) for d in (-4, -2, -1, 1, 2, 4)}


def condition_metrics(path: Path, group: str, seed: int) -> pd.DataFrame:
    frame = pd.read_csv(path)
    run_id = path.name.removesuffix(".csv.gz")
    if (set(frame.run_id) != {run_id} or set(frame.group) != {group}
            or set(frame.seed) != {seed}):
        raise ValueError(f"Unexpected run identity: {path}")
    shifted = frame.loc[frame['fill'].isin(('B', 'R', 'E'))]
    if (len(shifted) != 360_000
            or shifted.duplicated(['image_id', 'dx', 'dy', 'fill']).any()
            or set(map(tuple, shifted[['dx', 'dy']].to_numpy())) != SHIFTS):
        raise ValueError(f"Incomplete or duplicated shift grid: {path}")
    wide = shifted.pivot(index=['image_id', 'label', 'dx', 'dy'],
                         columns='fill', values='pred').reset_index()
    if len(wide) != 120_000 or wide[['B', 'R', 'E']].isna().any().any():
        raise ValueError(f"Unmatched fill predictions or labels: {path}")
    wide['magnitude'] = wide.dx.abs() + wide.dy.abs()
    wide['direction'] = np.select([wide.dx.gt(0), wide.dx.lt(0), wide.dy.gt(0)],
                                  ['right', 'left', 'down'], default='up')
    wide['both_correct_accuracy'] = wide.B.eq(wide.label) & wide.R.eq(wide.label)
    wide['disagreement_rate'] = wide.B.ne(wide.R)
    wide['same_wrong_rate'] = wide.B.eq(wide.R) & wide.B.ne(wide.label)
    for fill in 'BRE':
        wide['accuracy_' + fill] = wide[fill].eq(wide.label)
    grouped = wide.groupby(['magnitude', 'direction'])
    if not grouped.size().eq(10_000).all() or len(grouped) != 12:
        raise ValueError(f"Unexpected condition size: {path}")
    if not grouped.image_id.nunique().eq(10_000).all():
        raise ValueError(f"Repeated image within a condition: {path}")
    return grouped[list(METRICS)].mean() * 100.0


def rebuild(predictions: Path, output: Path) -> pd.DataFrame:
    rows = []
    for seed in SEEDS:
        ce_id, js_id = f'pair-ce-s{seed}', f'pair-js-s{seed}'
        ce = condition_metrics(predictions / f'{ce_id}.csv.gz', 'Pair-CE', seed)
        js = condition_metrics(predictions / f'{js_id}.csv.gz', 'Pair-JS', seed)
        delta = (js - ce).rename(columns={m: m + '_pp' for m in METRICS}).reset_index()
        delta.insert(0, 'seed', seed)
        delta.insert(1, 'run_id_ce', ce_id)
        delta.insert(2, 'run_id_js', js_id)
        delta['n_pairs_per_run_condition'] = 10_000
        delta['analysis_status'] = STATUS
        rows.append(delta)
    result = pd.concat(rows, ignore_index=True).sort_values(['seed', 'magnitude', 'direction'])
    if len(result) != 36 or result.duplicated(['seed', 'magnitude', 'direction']).any():
        raise ValueError('Expected exactly 36 unique paired conditions.')
    output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output, index=False, float_format='%.12g')
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--predictions', type=Path, default=ROOT / 'results/predictions')
    parser.add_argument('--output', type=Path, default=ROOT / 'results/posthoc_direction_magnitude.csv')
    args = parser.parse_args()
    result = rebuild(args.predictions, args.output)
    print(f'Saved {len(result)} post-hoc descriptive paired conditions to {args.output}; saved predictions only.')


if __name__ == '__main__':
    main()
