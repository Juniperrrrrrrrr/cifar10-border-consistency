"""Synthetic checks only: none of these fixtures are CIFAR-10 results."""
import json
import hashlib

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
            prediction = predictions / f"{group}-{seed}.csv.gz"
            synthetic_frame(group, seed).to_csv(prediction, index=False)
            (predictions / f"{group}-{seed}.json").write_text(json.dumps({"provenance": {
                "split": "test", "predictions_sha256": hashlib.sha256(prediction.read_bytes()).hexdigest()}}))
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


def test_protocol_lock_must_be_explicitly_true_with_registered_configs(tmp_path):
    from src.evaluate import load_protocol_lock
    folder = tmp_path / "research"
    folder.mkdir()
    lock_path = folder / "protocol_lock.json"
    for value in [{}, {"locked": False}, {"locked": "true"}, {"locked": True, "configs": []}]:
        lock_path.write_text(json.dumps(value))
        with pytest.raises(RuntimeError):
            load_protocol_lock(tmp_path)
    lock_path.write_text(json.dumps({"locked": True, "configs": ["configs/run.json"]}))
    assert load_protocol_lock(tmp_path)["locked"] is True


def test_checkpoint_must_match_locked_configuration(tmp_path):
    from src.evaluate import validate_registered_checkpoint
    (tmp_path / "configs").mkdir()
    config = {"run_id": "pair-js-s17", "group": "Pair-JS", "seed": 17, "epochs": 60}
    (tmp_path / "configs/run.json").write_text(json.dumps(config))
    lock = {"locked": True, "configs": ["configs/run.json"]}
    state = {"config": config.copy(), "group": "Pair-JS", "seed": 17, "epoch": 60}
    assert validate_registered_checkpoint(state, lock, tmp_path) == "pair-js-s17"
    for field, value in [("epochs", 1), ("run_id", "unregistered")]:
        altered = {**state, "config": {**config, field: value}}
        with pytest.raises(RuntimeError, match="does not match"):
            validate_registered_checkpoint(altered, lock, tmp_path)
    with pytest.raises(RuntimeError, match="group/seed"):
        validate_registered_checkpoint({**state, "seed": 29}, lock, tmp_path)
    with pytest.raises(RuntimeError, match="last registered"):
        validate_registered_checkpoint({**state, "epoch": 59}, lock, tmp_path)
    truncated_config = {**config, "max_steps": 3}
    (tmp_path / "configs/run.json").write_text(json.dumps(truncated_config))
    with pytest.raises(RuntimeError, match="Truncated smoke"):
        validate_registered_checkpoint({**state, "config": truncated_config}, lock, tmp_path)


def test_analysis_refuses_validation_provenance(tmp_path):
    prediction = tmp_path / "Pair-CE-17.csv.gz"
    synthetic_frame().to_csv(prediction, index=False)
    sidecar = tmp_path / "Pair-CE-17.json"
    sidecar.write_text(json.dumps({"provenance": {"split": "validation",
                                               "predictions_sha256": hashlib.sha256(prediction.read_bytes()).hexdigest()}}))
    with pytest.raises(ValueError, match="Only final-test"):
        analyze(tmp_path, tmp_path / "output", make_plot=False)
    sidecar.write_text(json.dumps({"provenance": {"split": "test", "predictions_sha256": "stale"}}))
    with pytest.raises(ValueError, match="checksum"):
        analyze(tmp_path, tmp_path / "output", make_plot=False)


def test_public_compact_metadata_rebuilds_all_tables_without_local_runs(tmp_path):
    """The public prediction+metadata evidence suffices in a clean checkout."""
    from src.analyze import COST_KEYS
    results = tmp_path / "results"
    predictions = results / "predictions"
    predictions.mkdir(parents=True)
    local_runs = tmp_path / "runs"
    for group in ["Pair-CE", "Pair-JS"]:
        for seed in [17, 29, 43]:
            run_id = f"{group}-{seed}"
            prediction = predictions / f"{run_id}.csv.gz"
            synthetic_frame(group, seed).to_csv(prediction, index=False)
            (predictions / f"{run_id}.json").write_text(json.dumps({"provenance": {
                "split": "test", "predictions_sha256": hashlib.sha256(prediction.read_bytes()).hexdigest()}}))
            compact = {
                "training_seconds": 120.5, "peak_memory_bytes": 12345678,
                "original_images_processed": 90000, "transformed_images_processed": 180000,
                "epochs": 2, "device": "synthetic-cpu", "initialization_sha256": "synthetic-shared-init",
                "epoch_seconds": [60.0, 60.5],
            }
            local = local_runs / run_id
            public = results / "runs" / run_id
            local.mkdir(parents=True)
            public.mkdir(parents=True)
            (local / "metadata.json").write_text(json.dumps({**compact, "private_training_fields": "not needed"}))
            (public / "metadata.json").write_text(json.dumps(compact))
    local_output = tmp_path / "local-tables"
    clean_output = tmp_path / "clean-tables"
    local_report = analyze(predictions, local_output, runs_root=local_runs, make_plot=False)
    # This nonexistent runs root represents a clean checkout with only public
    # compact results/runs metadata; no checkpoint or original dataset exists.
    clean_report = analyze(predictions, clean_output, runs_root=tmp_path / "no-local-runs", make_plot=False)
    assert local_report == clean_report
    assert len(list(local_output.glob("*.csv"))) == 8
    for local_table in local_output.glob("*.csv"):
        pd.testing.assert_frame_equal(pd.read_csv(local_table), pd.read_csv(clean_output / local_table.name))
    summary = pd.read_csv(clean_output / "summary.csv")
    assert summary.metadata_available.all()
    assert summary[COST_KEYS].notna().all().all()
    assert summary.training_seconds.eq(120.5).all()
    assert summary.mean_epoch_seconds.eq(60.25).all()
