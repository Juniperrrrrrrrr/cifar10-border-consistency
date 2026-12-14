"""Synthetic checks only: none of these fixtures are CIFAR-10 results."""
import json

import numpy as np
import pandas as pd
import pytest

from src.analyze import RATE_METRICS, analyze, paired_statistics
from src.evaluate import COLUMNS, EVAL_SHIFTS, metrics_from_frame


def synthetic_frame(group="Pair-CE", seed=17, full=True):
    rows = []
    truth, black, reflect = [0, 1, 2, 3], [0, 1, 1, 1], [0, 2, 2, 1]
    shifts = EVAL_SHIFTS if full else [(1, 0)]
    for image_id, y in enumerate(truth):
        common = [f"{group}-{seed}", group, seed, image_id, y]
        rows.append([*common, 0, 0, "clean", y])
        for dx, dy in shifts:
            for fill, pred in (("B", black[image_id]), ("R", reflect[image_id]), ("E", black[image_id])):
                rows.append([*common, dx, dy, fill, pred])
    return pd.DataFrame(rows, columns=COLUMNS)


def test_task_reference_metrics_and_full_counts():
    result = metrics_from_frame(synthetic_frame(), require_full_grid=True)
    assert result["overall"]["disagreement_rate"] == 0.5
    assert result["overall"]["both_correct_accuracy"] == 0.25
    assert result["overall"]["same_wrong_rate"] == 0.25
    assert result["overall"]["clean_accuracy"] == 1
    assert result["accuracy_by_fill"] == {"B": 0.5, "R": 0.5, "E": 0.5}
    assert result["integrity"]["n_pairs"] == 48
    assert result["integrity"]["n_rows"] == 148
    for item in result["by_magnitude"] + result["by_direction"]:
        assert item["disagreement_rate"] + item["both_correct_accuracy"] + item["same_wrong_rate"] == 1


def test_alignment_is_by_keys_not_row_order():
    df = synthetic_frame()
    assert metrics_from_frame(df.sample(frac=1, random_state=9), True) == metrics_from_frame(df, True)


@pytest.mark.parametrize("failure", ["duplicate", "missing_branch", "wrong_label", "fractional", "bad_shift", "mixed_runs"])
def test_rejects_corrupted_predictions(failure):
    df = synthetic_frame()
    if failure == "duplicate":
        df = pd.concat([df, df.iloc[[0]]], ignore_index=True)
    elif failure == "missing_branch":
        df = df.drop(df.index[df.fill.eq("E")][0])
    elif failure == "wrong_label":
        df.loc[1, "label"] = 9
    elif failure == "fractional":
        df["pred"] = df.pred.astype(float)
        df.loc[1, "pred"] = 0.5
    elif failure == "bad_shift":
        df.loc[1, "dx"] = 3
    else:
        df.loc[1, "run_id"] = "other"
    with pytest.raises(ValueError):
        metrics_from_frame(df, True)


def test_partial_grid_is_never_a_complete_evaluation():
    df = synthetic_frame(full=False)
    assert metrics_from_frame(df)["integrity"]["n_pairs"] == 4
    with pytest.raises(ValueError, match="Incomplete"):
        metrics_from_frame(df, True)


def test_paired_stats_use_seed_differences_percentage_points_and_sample_std():
    rows = []
    for seed, delta in zip([17, 29, 43], [1.0, 3.0, 5.0]):
        for group, change in [("Pair-CE", 0.0), ("Pair-JS", delta)]:
            rows.append({"seed": seed, "group": group, "run_id": f"{group}-{seed}",
                         "sample_signature": "same", **{m + "_pct": 50.0 + change for m in RATE_METRICS}})
    deltas, result = paired_statistics(pd.DataFrame(rows))
    assert deltas["both_correct_accuracy_pp"].tolist() == [1.0, 3.0, 5.0]
    assert result.mean_pp.eq(3.0).all()
    assert result.sample_std_pp.eq(2.0).all()
    assert result.n_seeds.eq(3).all()
    broken = pd.DataFrame(rows)
    broken.loc[1, "sample_signature"] = "different-image-ids"
    with pytest.raises(ValueError, match="Unmatched"):
        paired_statistics(broken)


def test_rebuilds_tables_from_gzip_predictions(tmp_path):
    predictions, output = tmp_path / "predictions", tmp_path / "tables"
    predictions.mkdir()
    for group in ["Pair-CE", "Pair-JS"]:
        for seed in [17, 29, 43]:
            synthetic_frame(group, seed).to_csv(predictions / f"{group}-{seed}.csv.gz", index=False)
    result = analyze(predictions, output, runs_root=tmp_path / "runs", make_plot=False)
    assert result["n_runs"] == 6
    assert result["n_paired_seeds"] == 3
    assert result["paired_seed_sets_complete"]
    summary = pd.read_csv(output / "summary.csv")
    assert summary.disagreement_rate_pct.eq(50.0).all()
    assert summary.both_correct_accuracy_pct.eq(25.0).all()
    paired = pd.read_csv(output / "paired_summary.csv")
    assert paired.mean_pp.eq(0.0).all()
    assert paired.sample_std_pp.eq(0.0).all()
    assert len(pd.read_csv(output / "by_magnitude.csv")) == 18
    assert len(pd.read_csv(output / "paired_by_direction.csv")) == 12
    assert json.loads((output / "analysis_provenance.json").read_text())["n_runs"] == 6


def test_test_gate_fails_before_checkpoint_or_dataset_access(tmp_path, monkeypatch):
    from argparse import Namespace
    import src.evaluate as module
    monkeypatch.setattr(module, "PROJECT_ROOT", tmp_path)
    with pytest.raises(RuntimeError, match="protocol_lock"):
        module.evaluate(Namespace(split="test", batch_size=8, checkpoint="missing.pt", output="unused.csv.gz"))


def test_one_training_seed_has_undefined_sample_standard_deviation():
    rows = [{"seed": 17, "group": group, "run_id": group, "sample_signature": "same",
             **{m + "_pct": value for m in RATE_METRICS}}
            for group, value in [("Pair-CE", 50), ("Pair-JS", 55)]]
    _, result = paired_statistics(pd.DataFrame(rows))
    assert result.mean_pp.eq(5.0).all()
    assert result.sample_std_pp.isna().all()
    assert result.n_seeds.eq(1).all()
