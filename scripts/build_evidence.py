#!/usr/bin/env python3
"""Audit a complete locked campaign and generate paper evidence from real CSVs.

No training, test-set loading, or inference occurs here. Missing or inconsistent
inputs stop generation; no placeholder result is ever written. This is a
numerical/provenance audit and a descriptive evidence collection step, not an
independent semantic result-to-claim review.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
from datetime import datetime
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
GROUPS = ["Black", "Reflect", "Pair-CE", "Pair-JS"]
SEEDS = [17, 29, 43]
METRICS = ["clean_accuracy", "both_correct_accuracy", "disagreement_rate", "same_wrong_rate",
           "accuracy_B", "accuracy_R", "accuracy_E"]
PAIRED_METRICS = METRICS[1:]
FILES = ["summary.csv", "group_summary.csv", "paired_deltas.csv", "paired_summary.csv",
         "by_magnitude.csv", "by_direction.csv"]
LABELS = {"clean_accuracy": "Clean accuracy", "both_correct_accuracy": "Both-correct accuracy",
          "disagreement_rate": "Disagreement rate", "same_wrong_rate": "Same-wrong rate",
          "accuracy_B": "Black-fill accuracy", "accuracy_R": "Reflect-fill accuracy",
          "accuracy_E": "Replicate-fill accuracy"}


class EvidenceError(ValueError):
    """An input does not satisfy the registered complete-campaign contract."""


def require(condition, message):
    if not bool(condition):
        raise EvidenceError(message)


def close(actual, expected, message, atol=1e-6):
    require(np.allclose(np.asarray(actual, dtype=float), np.asarray(expected, dtype=float),
                        rtol=1e-8, atol=atol, equal_nan=False), message)


def read_json(path):
    require(path.is_file(), f"Missing required input: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def columns(frame, expected, name):
    missing = set(expected) - set(frame.columns)
    require(not missing, f"{name} lacks columns: {sorted(missing)}")
    require(not frame[list(expected)].isna().any().any(), f"Missing values in {name}")


def rate_checks(frame, name, metrics):
    names = [metric + "_pct" for metric in metrics]
    columns(frame, names, name)
    values = frame[names].to_numpy(dtype=float)
    require(np.isfinite(values).all() and ((values >= 0) & (values <= 100)).all(),
            f"Nonfinite or out-of-range percentage in {name}")
    close(frame[[metric + "_pct" for metric in
                 ["both_correct_accuracy", "disagreement_rate", "same_wrong_rate"]]].sum(axis=1),
          100, f"The outcome partition does not sum to 100% in {name}")


def identities(frame):
    return {(str(row.group), int(row.seed)) for row in frame.itertuples()}


def audit_inputs(root, results, runs_root):
    """Read and validate all inputs before any narrative or TeX is generated."""
    lock = read_json(root / "research" / "protocol_lock.json")
    require(lock.get("locked") is True, "Protocol is not locked")
    require(lock.get("test_access_before_lock") is False, "Test access before lock was not excluded")
    require(lock.get("epochs") == 12, "This evidence builder expects the registered 12-epoch campaign")
    require(lock.get("seeds") == SEEDS and lock.get("groups") == GROUPS,
            "Locked seed/group grid differs from the registered campaign")
    require(lock.get("lambda") == {"Pair-CE": 0.0, "Pair-JS": 1.0}, "Unexpected JS coefficients")
    require(lock.get("checkpoint_selection") == "last epoch", "Checkpoint selection differs")
    require(lock.get("optional_lambda_sweep") is False, "Optional lambda sweep is not registered here")
    configs = []
    for name in lock["configs"]:
        path = Path(name)
        configs.append(read_json(path if path.is_absolute() else root / path))
    expected = {(group, seed) for group in GROUPS for seed in SEEDS}
    require(len(configs) == 12 and identities(pd.DataFrame(configs)) == expected,
            "Protocol does not enumerate exactly four groups by three seeds")
    require(len({config["run_id"] for config in configs}) == 12, "Duplicate registered run ID")
    require(all(config["epochs"] == 12 and not config.get("max_steps") for config in configs),
            "Registered config is incomplete or truncated")
    tables = {}
    for name in FILES:
        path = results / name
        require(path.is_file(), f"Results are not complete: missing {path}")
        tables[name] = pd.read_csv(path)
    summary = tables["summary.csv"]
    columns(summary, ["run_id", "group", "seed", "n_images", "n_rows", "n_pairs",
                      "n_shifted_inputs", "partition_sum", "training_seconds", "peak_memory_bytes",
                      "original_images_processed", "transformed_images_processed", "epochs",
                      "initialization_sha256", "device", "metadata_available", "full_grid_required",
                      "sample_signature", "mean_epoch_seconds"], "summary.csv")
    require(len(summary) == 12 and identities(summary) == expected, "Summary does not contain exactly 12 formal runs")
    require(not summary.duplicated(["group", "seed"]).any() and not summary.run_id.duplicated().any(),
            "Duplicate group/seed or run ID in summary")
    require(set(summary.run_id) == {config["run_id"] for config in configs}, "Summary run IDs differ from lock")
    rate_checks(summary, "summary.csv", METRICS)
    for key, count in [("n_images", 10000), ("n_rows", 370000), ("n_pairs", 120000),
                       ("n_shifted_inputs", 360000), ("epochs", 12)]:
        close(summary[key], count, f"Incorrect {key} in summary", atol=0)
    close(summary.partition_sum, 1, "Partition sum differs from one")
    require(summary.full_grid_required.eq(True).all() and summary.metadata_available.eq(True).all(),
            "Complete prediction grids and metadata must be available for every formal run")
    records = {}
    normalization = None
    for config in configs:
        run_id = config["run_id"]
        folder = runs_root / run_id
        metadata = read_json(folder / "metadata.json")
        run_config = read_json(folder / "config.json")
        augmentation = read_json(folder / "augmentations.json")
        epoch_path = folder / "epochs.csv"
        require(epoch_path.is_file(), f"Missing epoch log: {run_id}")
        epochs = pd.read_csv(epoch_path)
        columns(epochs, ["epoch", "loss", "ce", "js", "lr", "seconds", "original_images",
                         "augmentation_sha256"], f"{run_id}/epochs.csv")
        require(metadata.get("status") == "completed", f"Formal run is not completed: {run_id}")
        require(metadata.get("run_id") == run_id and metadata.get("group") == config["group"]
                and metadata.get("seed") == config["seed"], f"Metadata identity differs: {run_id}")
        require(metadata.get("config") == run_config == config, f"Config differs from the lock: {run_id}")
        require(metadata.get("epochs") == metadata.get("epochs_completed") == len(epochs) == 12,
                f"Expected exactly 12 completed epochs: {run_id}")
        require(epochs.epoch.tolist() == list(range(1, 13)), f"Nonsequential epoch log: {run_id}")
        require(epochs.original_images.eq(45000).all(), f"An epoch omitted training examples: {run_id}")
        numeric = epochs[["loss", "ce", "js", "lr", "seconds"]].to_numpy(dtype=float)
        require(np.isfinite(numeric).all() and epochs.seconds.gt(0).all(), f"Invalid training log: {run_id}")
        coefficient = 1.0 if config["group"] == "Pair-JS" else 0.0
        close(epochs.loss, epochs.ce + coefficient * epochs.js, f"Loss decomposition differs: {run_id}", atol=2e-6)
        require(len(augmentation) == 12 and [item["epoch"] for item in augmentation] == list(range(1, 13)),
                f"Incomplete augmentation record: {run_id}")
        require(all(isinstance(item.get("sha256"), str) and len(item["sha256"]) == 64 for item in augmentation),
                f"Invalid augmentation digest: {run_id}")
        require(epochs.augmentation_sha256.tolist() == [item["sha256"] for item in augmentation],
                f"Epoch log and augmentation record disagree: {run_id}")
        require(isinstance(metadata.get("initialization_sha256"), str)
                and len(metadata["initialization_sha256"]) == 64, f"Missing initialization digest: {run_id}")
        multiplier = 2 if config["group"].startswith("Pair-") else 1
        require(metadata.get("original_images_processed") == 540000
                and metadata.get("transformed_images_processed") == 540000 * multiplier,
                f"Training input counts differ: {run_id}")
        require(metadata.get("device") == config["device"] == lock["device"], f"Training device differs: {run_id}")
        require(metadata.get("training_seconds", 0) > 0 and metadata.get("peak_memory_bytes", -1) >= 0,
                f"Invalid training cost: {run_id}")
        close(metadata.get("epoch_seconds", []), epochs.seconds, f"Metadata epoch timings differ: {run_id}")
        require(metadata["training_seconds"] >= float(epochs.seconds.sum()), f"Total training time is too short: {run_id}")
        row = summary.loc[summary.run_id.eq(run_id)].iloc[0]
        for key in ["training_seconds", "peak_memory_bytes", "original_images_processed",
                    "transformed_images_processed", "epochs"]:
            close(row[key], metadata[key], f"Summary and metadata differ ({key}): {run_id}")
        close(row.mean_epoch_seconds, epochs.seconds.mean(), f"Mean epoch time differs: {run_id}")
        require(row.initialization_sha256 == metadata["initialization_sha256"], f"Initialization differs: {run_id}")
        require(row.device == metadata["device"], f"Summary device differs: {run_id}")
        moments = metadata.get("normalization")
        require(isinstance(moments, dict) and moments.get("train_count") == 45000
                and moments.get("validation_count") == 5000 and moments.get("test_loaded") is False,
                f"Training-only normalization record missing: {run_id}")
        if normalization is None:
            normalization = moments
        require(moments == normalization, f"Normalization differs between groups: {run_id}")
        records[run_id] = {"metadata": metadata, "epochs": epochs, "augmentations": augmentation, "config": run_config}
    paired_audit = []
    for seed in SEEDS:
        selected = [records[config["run_id"]] for config in configs if config["seed"] == seed]
        require(len({record["metadata"]["initialization_sha256"] for record in selected}) == 1,
                f"Four groups do not share initial weights for seed {seed}")
        reference = selected[0]["augmentations"]
        require(all(record["augmentations"] == reference for record in selected),
                f"Four groups do not share all augmentation summaries for seed {seed}")
        signatures = summary.loc[summary.seed.eq(seed), "sample_signature"]
        require(signatures.nunique() == 1, f"Evaluation observations differ within seed {seed}")
        paired_audit.append({"seed": seed, "groups": GROUPS, "initialization_matches": True,
                             "all_12_augmentation_summaries_match": True, "evaluation_observations_match": True})
    for filename, condition, levels, pairs in [("by_magnitude.csv", "magnitude", [1, 2, 4], 40000),
                                               ("by_direction.csv", "direction", ["down", "left", "right", "up"], 30000)]:
        frame = tables[filename]
        columns(frame, ["run_id", "group", "seed", condition, "n_pairs"], filename)
        require(len(frame) == 12 * len(levels) and not frame.duplicated(["run_id", condition]).any(),
                f"Incomplete or repeated conditional rows: {filename}")
        rate_checks(frame, filename, PAIRED_METRICS)
        for run_id, part in frame.groupby("run_id"):
            require(run_id in records and set(part[condition]) == set(levels), f"Conditional grid differs: {filename}/{run_id}")
            require(identities(part) == {(records[run_id]["config"]["group"], records[run_id]["config"]["seed"])},
                    f"Conditional identity differs: {filename}/{run_id}")
            close(part.n_pairs, pairs, f"Conditional pair count differs: {filename}/{run_id}", atol=0)
            overall = summary.loc[summary.run_id.eq(run_id)].iloc[0]
            for metric in PAIRED_METRICS:
                close(np.average(part[metric + "_pct"], weights=part.n_pairs), overall[metric + "_pct"],
                      f"Conditional mean differs: {filename}/{run_id}/{metric}")
    group_summary = tables["group_summary.csv"]
    columns(group_summary, ["group", "metric", "mean_pct", "sample_std_pct", "n_seeds"], "group_summary.csv")
    require(len(group_summary) == 28 and not group_summary.duplicated(["group", "metric"]).any(), "Repeated or missing group statistics")
    for group in GROUPS:
        part = summary.loc[summary.group.eq(group)]
        for metric in METRICS:
            row = group_summary.loc[group_summary.group.eq(group) & group_summary.metric.eq(metric)]
            require(len(row) == 1 and row.iloc[0].n_seeds == 3, f"Missing three-seed group statistic: {group}/{metric}")
            close(row.iloc[0].mean_pct, part[metric + "_pct"].mean(), f"Group mean differs: {group}/{metric}")
            close(row.iloc[0].sample_std_pct, part[metric + "_pct"].std(ddof=1), f"Group sample SD differs: {group}/{metric}")
    deltas, paired = tables["paired_deltas.csv"], tables["paired_summary.csv"]
    columns(deltas, ["seed", "run_id_ce", "run_id_js"] + [metric + "_pp" for metric in METRICS], "paired_deltas.csv")
    columns(paired, ["metric", "mean_pp", "sample_std_pp", "n_seeds"], "paired_summary.csv")
    require(len(deltas) == 3 and set(deltas.seed) == set(SEEDS) and not deltas.seed.duplicated().any(), "Incomplete seed-paired deltas")
    require(len(paired) == 7 and set(paired.metric) == set(METRICS) and not paired.metric.duplicated().any(), "Incomplete paired summary")
    for row in deltas.itertuples():
        ce = summary.loc[summary.group.eq("Pair-CE") & summary.seed.eq(row.seed)].iloc[0]
        js = summary.loc[summary.group.eq("Pair-JS") & summary.seed.eq(row.seed)].iloc[0]
        require(row.run_id_ce == ce.run_id and row.run_id_js == js.run_id, f"Paired run identity differs: seed {row.seed}")
        for metric in METRICS:
            close(getattr(row, metric + "_pp"), js[metric + "_pct"] - ce[metric + "_pct"], f"Paired delta differs: {metric}/seed {row.seed}")
    for metric in METRICS:
        row = paired.loc[paired.metric.eq(metric)].iloc[0]
        require(row.n_seeds == 3, f"Paired statistic has wrong seed count: {metric}")
        close(row.mean_pp, deltas[metric + "_pp"].mean(), f"Paired mean differs: {metric}")
        close(row.sample_std_pp, deltas[metric + "_pp"].std(ddof=1), f"Paired sample SD differs: {metric}")
    audit = {"status": "passed", "audit_scope": "Locked-run logs and generated CSV numerical consistency; prediction grid counts come from src.evaluate/src.analyze validation, not a new inference run.",
             "generated_at": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(), "formal_runs": 12, "epochs_per_run": 12,
             "seeds": SEEDS, "groups": GROUPS, "inputs_per_model": 370000, "br_pairs_per_model": 120000,
             "total_evaluated_inputs": 4440000, "paired_checks": paired_audit,
             "checks": ["12 registered completed runs", "12 sequential full-data epochs per run", "locked configs and loss decomposition", "initial weights and all augmentation summaries match within seed", "shared training-only normalization", "training input counts and costs", "370000 inputs and 120000 B/R pairs per model", "paired outcomes sum to one", "magnitude and direction reproduce pooled metrics", "group and paired means/sample SD reproduce run rows"],
             "run_ids": sorted(records), "training_code_commits": sorted({record["metadata"]["code_commit"] for record in records.values()}),
             "memory_scope": "MPS maximum observed allocated bytes sampled after forward/backward, including resident training data; not exact hardware or allocator peak.",
             "semantic_claim_review": "Not performed by this script; descriptive findings require a separately recorded reviewer judgment."}
    return lock, tables, records, audit


def display_number(value, signed=False):
    # Report the decimal CSV value consistently at half-way ties.
    rounded = Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if rounded == 0:
        rounded = abs(rounded)
    return format(rounded, "+.2f" if signed else ".2f")


def fmt(mean, sd, signed=False):
    return display_number(mean, signed) + " ± " + display_number(sd)


def tex_value(mean, sd, signed=False):
    return rf"${display_number(mean, signed)} \pm {display_number(sd)}$"


def conditional_deltas(frame, condition):
    ce = frame.loc[frame.group.eq("Pair-CE")]
    js = frame.loc[frame.group.eq("Pair-JS")]
    aligned = ce.merge(js, on=["seed", condition], suffixes=("_ce", "_js"), validate="one_to_one")
    for metric in PAIRED_METRICS:
        aligned[metric + "_pp"] = aligned[metric + "_pct_js"] - aligned[metric + "_pct_ce"]
    return aligned


def make_outputs(tables, records, lock, audit):
    summary, groups = tables["summary.csv"], tables["group_summary.csv"]
    deltas, paired = tables["paired_deltas.csv"], tables["paired_summary.csv"]
    gs = {(row.group, row.metric): (row.mean_pct, row.sample_std_pct) for row in groups.itertuples()}
    ps = {row.metric: (row.mean_pp, row.sample_std_pp) for row in paired.itertuples()}
    paired_ids = ";".join(sorted(summary.loc[summary.group.isin(["Pair-CE", "Pair-JS"]), "run_id"]))
    per_run = summary.assign(_group_order=summary.group.map({group: rank for rank, group in enumerate(GROUPS)})).sort_values(["seed", "_group_order"])
    both, disagree = ps["both_correct_accuracy"][0], ps["disagreement_rate"][0]
    if both > 0 and disagree < 0:
        interpretation = "Both-correct accuracy increased and disagreement decreased on average in this short-budget setting. This is a joint improvement in the two reported mean metrics; it is not evidence of statistical significance or universal invariance."
    elif disagree < 0:
        interpretation = "Disagreement decreased on average without an increase in both-correct accuracy. This supports greater prediction agreement, but does not support an improvement in the main quality metric."
    elif both > 0:
        interpretation = "Both-correct accuracy increased on average, while disagreement did not decrease. A joint improvement in correctness and consistency is not supported."
    else:
        interpretation = "The mean results do not show a joint improvement in both-correct accuracy and disagreement. Negative or mixed effects are retained without changing the preregistered comparison."
    narrative = ["# Evidence narrative", "", "This file is generated only after the complete locked campaign passes the deterministic audit. It collects descriptive evidence; it does not substitute for the ARIS secondary-agent semantic claim review.", "",
                 "## Scope and completed runs", "", f"All {audit['formal_runs']} formal runs completed: four training groups × seeds 17, 29, and 43, each trained for 12 epochs on 45,000 CIFAR-10 images. The requested 60-epoch default was uniformly reduced before test access using the training-only timing pilot. Last-epoch checkpoints were evaluated; these are short-budget exploratory results, not converged 60-epoch benchmarks.", "",
                 "Every model used the same 10,000 official test images, clean plus 12 shifts × three fills: 370,000 inputs and 120,000 B/R pairs per model. Within a seed, all four groups share initialization and all 12 augmentation summaries. Source: `results/run_audit.json`, `research/protocol_lock.json`, and the compact run records in `results/runs/`.", "",
                 "## Primary paired comparison", "", "All deltas below are Pair-JS minus Pair-CE in percentage points (pp), mean ± sample standard deviation over the three training seeds. The 12 shifts of one image are not treated as independent observations.", "", "| Metric | Paired change (pp) | Positive-seed changes / 3 |", "|---|---:|---:|"]
    claims = []
    for number, metric in enumerate(METRICS, 1):
        mean, sd = ps[metric]
        positives = int(deltas[metric + "_pp"].gt(0).sum())
        narrative.append(f"| {LABELS[metric]} | {fmt(mean, sd, True)} | {positives} |")
        claims.append({"claim_id": f"D{number:02d}", "proposed_statement": f"Under the locked 12-epoch CIFAR-10 ResNet-20 protocol, Pair-JS minus Pair-CE changes {LABELS[metric].lower()} by {mean:+.4f} pp (sample SD {sd:.4f} pp over three seeds).",
                       "status": "descriptive measurement; semantic review pending", "metric": metric,
                       "estimate": mean, "uncertainty_sample_sd": sd, "units": "percentage points",
                       "source_csv": "results/paired_summary.csv;results/paired_deltas.csv;results/summary.csv",
                       "source_selector": f"paired_summary.metric={metric}; paired_deltas.seed=17,29,43",
                       "run_ids": paired_ids, "figure_or_table": ("Table 1; Table 3; Figure 2" if metric in ["both_correct_accuracy", "disagreement_rate"] else "Table 1; Table 3" if metric in ["clean_accuracy", "same_wrong_rate"] else "Table 2; Table 3"),
                       "scope": "CIFAR-10; ResNet-20; 12 epochs; three paired training seeds"})
    claims.append({"claim_id": "I01", "proposed_statement": interpretation,
                   "status": "candidate interpretation; semantic review pending", "metric": "joint primary outcomes",
                   "estimate": "", "uncertainty_sample_sd": "", "units": "descriptive",
                   "source_csv": "results/paired_summary.csv;results/paired_deltas.csv", "source_selector": "metrics=both_correct_accuracy,disagreement_rate; seeds=17,29,43",
                   "run_ids": paired_ids, "figure_or_table": "Table 1; Table 3; Figure 2",
                   "scope": "Mean directions only; no significance or general robustness claim"})
    narrative.extend(["", interpretation, "", "Source: `results/paired_summary.csv` (metric rows), `results/paired_deltas.csv` (seeds), and `results/summary.csv` (run-level metrics).",
                      "", "## Four-group results", "", "All rates are percentages, mean ± sample SD over seeds.", "", "| Group | Clean | Both correct | Disagreement | Same wrong | B | R | E (unseen fill) |", "|---|---:|---:|---:|---:|---:|---:|---:|"])
    for group in GROUPS:
        narrative.append("| " + group + " | " + " | ".join(fmt(*gs[group, metric]) for metric in METRICS) + " |")
    narrative.extend(["", "Source: `results/group_summary.csv` and `results/summary.csv`; paper Tables 1 and 2. E is replicate padding and was absent from training. Changes in clean accuracy and E accuracy are reported separately; lower disagreement alone does not establish improved correctness.", "", "## Per-seed primary outcomes", "", "| Seed | Both-correct change (pp) | Disagreement change (pp) | Clean change (pp) | E change (pp) |", "|---|---:|---:|---:|---:|"])
    for row in deltas.sort_values("seed").itertuples():
        narrative.append(f"| {row.seed} | {row.both_correct_accuracy_pp:+.3f} | {row.disagreement_rate_pp:+.3f} | {row.clean_accuracy_pp:+.3f} | {row.accuracy_E_pp:+.3f} |")
    narrative.extend(["", "## Complete per-run results", "", "Each row is one registered formal run, with rates in percent. All 12 rows below come directly from `results/summary.csv`; no across-seed averaging is applied. The unique run ID identifies its compact logs in `results/runs/<run_id>/`. Paper Table `tab:per-run-results` contains the same metrics, runtime, and observed-memory values.", "", "| Run ID | Group | Seed | Clean | Both correct | Disagreement | Same wrong | B | R | E | Train (s) | Observed MiB |", "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"])
    for row in per_run.itertuples():
        values = [display_number(getattr(row, metric + '_pct')) for metric in METRICS]
        values += [display_number(row.training_seconds), display_number(row.peak_memory_bytes/2**20)]
        narrative.append(f"| {row.run_id} | {row.group} | {row.seed} | " + " | ".join(values) + " |")
    narrative.extend(["", "Source: `results/summary.csv`, selected by `run_id`; audit: `results/run_audit.json`. Runtime and memory definitions match the training-cost section below."])
    for filename, condition, heading in [("by_magnitude.csv", "magnitude", "Shift-magnitude analysis"), ("by_direction.csv", "direction", "Direction analysis")]:
        derived = conditional_deltas(tables[filename], condition)
        narrative.extend(["", "## " + heading, "", "| " + condition.title() + " | Both-correct change (pp) | Disagreement change (pp) | E change (pp) |", "|---|---:|---:|---:|"])
        reversals = []
        for level, part in derived.groupby(condition, sort=True):
            narrative.append("| " + str(level) + " | " + " | ".join(fmt(part[metric + "_pp"].mean(), part[metric + "_pp"].std(ddof=1), True) for metric in ["both_correct_accuracy", "disagreement_rate", "accuracy_E"]) + " |")
            for metric in ["both_correct_accuracy", "disagreement_rate", "accuracy_E"]:
                mean = part[metric + "_pp"].mean()
                sd = part[metric + "_pp"].std(ddof=1)
                claims.append({"claim_id": f"C-{condition}-{level}-{metric}",
                               "proposed_statement": f"At {condition}={level}, the seed-paired {LABELS[metric].lower()} change is {mean:+.4f} pp (sample SD {sd:.4f} pp).",
                               "status": "conditional descriptive measurement; semantic review pending",
                               "metric": metric, "estimate": mean, "uncertainty_sample_sd": sd, "units": "percentage points",
                               "source_csv": f"results/{filename}", "source_selector": f"{condition}={level}; group=Pair-CE,Pair-JS; seed=17,29,43",
                               "run_ids": paired_ids, "figure_or_table": "Figure 2" if condition == "magnitude" else "Direction analysis in NARRATIVE_REPORT.md",
                               "scope": "Conditional means over three paired seeds; descriptive"})
            for metric in ["both_correct_accuracy", "disagreement_rate"]:
                mean = part[metric + "_pp"].mean()
                if mean * ps[metric][0] < 0:
                    reversals.append(f"{condition}={level}, {LABELS[metric].lower()} ({mean:+.3f} pp)")
        narrative.extend(["", "Opposite-sign conditional means relative to the pooled mean: " + ("; ".join(reversals) + "." if reversals else "none for the two primary metrics."),
                          "This statement concerns conditional means pooled across the three training seeds. It does not assert that every individual seed improves in every condition.",
                          f"Source: `results/{filename}`, matched by seed and {condition}; Figure 2 uses magnitude means and sample SD over seeds. These are descriptive conditional analyses."])
        adverse = derived.loc[derived.both_correct_accuracy_pp.lt(0) | derived.disagreement_rate_pp.gt(0)].sort_values(["seed", condition])
        narrative.extend(["", "### Individual-seed conditional counterexamples", "",
                          "Scope: individual training seeds, separate from the across-seed conditional means above. Every seed/condition with a negative both-correct change or a positive disagreement change is listed below; all changes are Pair-JS minus Pair-CE in percentage points. Same-wrong changes are retained to distinguish agreement from correctness. These are fixed-condition descriptive results, not newly selected experiments."])
        if adverse.empty:
            narrative.append("No individual seed/condition has both-correct change < 0 or disagreement change > 0.")
        else:
            narrative.extend(["", "| Seed | " + condition.title() + " | Both-correct change (pp) | Disagreement change (pp) | Same-wrong change (pp) |",
                              "|---:|---|---:|---:|---:|"])
            source_selectors = []
            for row in adverse.itertuples():
                level = getattr(row, condition)
                narrative.append(f"| {row.seed} | {level} | {row.both_correct_accuracy_pp:+.7f} | {row.disagreement_rate_pp:+.7f} | {row.same_wrong_rate_pp:+.7f} |")
                selector = f"seed={row.seed}; {condition}={level}; group=Pair-CE,Pair-JS"
                for metric in ["both_correct_accuracy", "disagreement_rate", "same_wrong_rate"]:
                    estimate = getattr(row, metric + "_pp")
                    claims.append({"claim_id": f"S-{condition}-{level}-s{row.seed}-{metric}",
                                   "proposed_statement": f"For seed {row.seed} at {condition}={level}, Pair-JS minus Pair-CE changes {LABELS[metric].lower()} by {estimate:+.7f} pp. This individual-seed condition is separate from the across-seed conditional mean.",
                                   "status": "individual-seed descriptive counterexample; semantic review pending",
                                   "metric": metric, "estimate": estimate, "uncertainty_sample_sd": "", "units": "percentage points",
                                   "source_csv": f"results/{filename}", "source_selector": selector,
                                   "run_ids": row.run_id_ce + ";" + row.run_id_js,
                                   "figure_or_table": heading + ": individual-seed conditional counterexamples in NARRATIVE_REPORT.md",
                                   "scope": "One training seed and one preregistered condition, aggregated over all corresponding image/shift pairs; no across-seed SD or uniform-improvement claim"})
                source_selectors.append(f"Source selector: `results/{filename}` with `{selector}`; paired runs `{row.run_id_ce}` and `{row.run_id_js}`.")
            narrative.extend(["", "\n\n".join(source_selectors)])
    narrative.extend(["", "## Training cost", "", "Training time excludes data loading, preloading, and initialization; it includes logging and checkpoint writes. MPS memory is the maximum observed allocated bytes sampled after forward/backward and includes resident training data. It is not an exact hardware or allocator peak.", "", "| Group | Total time per run (s) | Epoch time (s) | Observed allocated MiB | Originals per run | Transformed inputs per run |", "|---|---:|---:|---:|---:|---:|"])
    for group in GROUPS:
        part = summary.loc[summary.group.eq(group)]
        narrative.append(f"| {group} | {fmt(part.training_seconds.mean(), part.training_seconds.std(ddof=1))} | {fmt(part.mean_epoch_seconds.mean(), part.mean_epoch_seconds.std(ddof=1))} | {fmt(part.peak_memory_bytes.mean()/2**20, part.peak_memory_bytes.std(ddof=1)/2**20)} | {int(part.original_images_processed.iloc[0]):,} | {int(part.transformed_images_processed.iloc[0]):,} |")
        claims.append({"claim_id": "T-" + group, "proposed_statement": f"{group} mean training runtime is {part.training_seconds.mean():.4f} seconds (sample SD {part.training_seconds.std(ddof=1):.4f}); observed MPS allocated memory is {part.peak_memory_bytes.mean()/2**20:.4f} MiB on average.",
                       "status": "descriptive cost measurement", "metric": "training_seconds", "estimate": part.training_seconds.mean(),
                       "uncertainty_sample_sd": part.training_seconds.std(ddof=1), "units": "seconds",
                       "source_csv": "results/summary.csv", "source_selector": f"group={group}; seed=17,29,43",
                       "run_ids": ";".join(sorted(part.run_id)), "figure_or_table": "Table 1",
                       "scope": "Training loop with logs/checkpoints; memory is observed allocated bytes, not hardware peak"})
    ce_cost = summary.loc[summary.group.eq("Pair-CE"), "training_seconds"].mean()
    js_cost = summary.loc[summary.group.eq("Pair-JS"), "training_seconds"].mean()
    narrative.extend(["", f"Total formal training time: {summary.training_seconds.sum():.2f} s ({summary.training_seconds.sum()/3600:.3f} hours). Pair-JS / Pair-CE mean runtime ratio: {js_cost/ce_cost:.3f}. Single-input reference groups process half as many transformed inputs per epoch, so differences from those groups do not isolate the JS term.", "", "Source: `results/summary.csv` and `results/runs/<run_id>/{metadata.json,epochs.csv,config.json,augmentations.json}`.", "", "## Claims and limitations", "", "The measured differences concern input-fill sensitivity conditional on identical displacement, flipping, and retained pixels. They do not attribute the entire clean-to-shift accuracy gap to border pixels. This study uses one dataset, one small backbone, artificial shifts, only three seeds, and a uniformly shortened 12-epoch budget. Backend nondeterminism may remain on MPS. No statistical-significance claim, first-method claim, or universal-robustness claim follows from these tables.", "", "Figure 1 uses the registered test image and real transformed pixels. Figure 3 uses registered seed-17 selection conditions and may show both successes and failures. Selection provenance is `results/figures_provenance.json` and `results/cases.csv`; their existence is checked by the separate figure-generation step.", "", "Candidate statements and exact CSV selectors are recorded in `research/claims_evidence.csv`. Numerical consistency passed; independent semantic review is a separate, explicitly recorded ARIS step."])
    tex = ["% Generated by scripts/build_evidence.py from audited real CSVs. Do not edit by hand.",
           "% Load once. Call MainResultsTable, FillResultsTable, SeedDeltasTable, PerRunResultsTable where wanted.",
           "% Macros carrying rate/delta values include math mode but do not include percent or pp units.",
           rf"\newcommand{{\FormalRunCount}}{{{len(summary)}}}", rf"\newcommand{{\FormalEpochCount}}{{{lock['epochs']}}}"]
    macro_names = {"clean_accuracy": "Clean", "both_correct_accuracy": "BothCorrect", "disagreement_rate": "Disagreement", "same_wrong_rate": "SameWrong", "accuracy_B": "Black", "accuracy_R": "Reflect", "accuracy_E": "Replicate"}
    for metric, suffix in macro_names.items():
        for group, prefix in [("Pair-CE", "PairCE"), ("Pair-JS", "PairJS")]:
            mean, sd = gs[group, metric]
            tex.append(rf"\newcommand{{\{prefix}{suffix}}}{{{tex_value(mean, sd)}}}")
        mean, sd = ps[metric]
        tex.append(rf"\newcommand{{\Delta{suffix}}}{{{tex_value(mean, sd, True)}}}")
        tex.append(rf"\newcommand{{\MeanDelta{suffix}}}{{{display_number(mean, True)}}}")
    tex.extend([r"\newcommand{\MainResultsTable}{%", r"\begin{table*}[t]", r"\centering\small",
                r"\caption{Four-group results for the locked 12-epoch protocol. Rates are percentages; entries are mean $\pm$ sample standard deviation over three training seeds. B/R/E denote black/reflection/replication. Both-correct, disagreement, and same-wrong use 10,000 test images times 12 equally weighted axial shifts. Time is seconds per training run. Memory is maximum observed MPS allocated MiB, including resident training data, not an exact hardware peak.}",
                r"\label{tab:main-results}", r"\resizebox{\textwidth}{!}{%", r"\begin{tabular}{lrrrrrrr}", r"\toprule",
                r"Group & Clean $\uparrow$ & Both correct $\uparrow$ & Disagree $\downarrow$ & Same wrong $\downarrow$ & Train (s) & Epoch (s) & Observed MiB \\", r"\midrule"])
    for group in GROUPS:
        part = summary.loc[summary.group.eq(group)]
        values = [tex_value(*gs[group, metric]) for metric in METRICS[:4]]
        values += [tex_value(part.training_seconds.mean(), part.training_seconds.std(ddof=1)), tex_value(part.mean_epoch_seconds.mean(), part.mean_epoch_seconds.std(ddof=1)), tex_value(part.peak_memory_bytes.mean()/2**20, part.peak_memory_bytes.std(ddof=1)/2**20)]
        tex.append(group + " & " + " & ".join(values) + r" \\")
    tex.extend([r"\bottomrule", r"\end{tabular}", "}", r"\end{table*}", "}",
                r"\newcommand{\FillResultsTable}{%", r"\begin{table}[t]", r"\centering\small",
                r"\caption{Shifted accuracy by fill (\%). Replicate (E) is unseen during training. Mean $\pm$ sample SD over three seeds; the last row is the seed-paired Pair-JS minus Pair-CE difference in percentage points.}",
                r"\label{tab:fill-results}", r"\resizebox{\columnwidth}{!}{%", r"\begin{tabular}{lrrr}", r"\toprule", r"Group & Black (B) & Reflect (R) & Replicate (E) \\", r"\midrule"])
    for group in GROUPS:
        tex.append(group + " & " + " & ".join(tex_value(*gs[group, metric]) for metric in ["accuracy_B", "accuracy_R", "accuracy_E"]) + r" \\")
    tex.extend([r"\midrule", r"JS $-$ CE (pp) & " + " & ".join(tex_value(*ps[metric], signed=True) for metric in ["accuracy_B", "accuracy_R", "accuracy_E"]) + r" \\", r"\bottomrule", r"\end{tabular}", "}", r"\end{table}", "}",
                r"\newcommand{\SeedDeltasTable}{%", r"\begin{table*}[t]", r"\centering\small",
                r"\caption{Seed-paired changes, Pair-JS minus Pair-CE, in percentage points. B/R/E denote black/reflection/replication. Paired outcomes use 120,000 equally weighted image/shift pairs per model. The last row reports the mean and sample SD over seeds, not over translated observations.}",
                r"\label{tab:seed-deltas}", r"\resizebox{\textwidth}{!}{%", r"\begin{tabular}{lrrrrrrr}", r"\toprule",
                r"Seed & Clean & Both correct & Disagree & Same wrong & B & R & E \\", r"\midrule"])
    for row in deltas.sort_values("seed").itertuples():
        tex.append(str(row.seed) + " & " + " & ".join("$" + display_number(getattr(row, metric + '_pp'), True) + "$" for metric in METRICS) + r" \\")
    tex.extend([r"\midrule", r"Mean $\pm$ SD & " + " & ".join(tex_value(*ps[metric], signed=True) for metric in METRICS) + r" \\", r"\bottomrule", r"\end{tabular}", "}", r"\end{table*}", "}"])
    tex.extend([r"\newcommand{\PerRunResultsTable}{%", r"\begin{table*}[t]", r"\centering\scriptsize",
                r"\caption{Complete results for all 12 registered runs, ordered by seed and training group. Rates are percentages and come directly from \texttt{results/summary.csv}; no seed averaging is applied. Both and Disagr. denote B/R both-correct accuracy and disagreement. B/R/E denote black/reflection/replication; paired outcomes use 120,000 equally weighted image/shift pairs per model. Runtime is total training seconds. Observed memory is the maximum sampled MPS allocated MiB, including resident training data, not exact hardware peak memory.}",
                r"\label{tab:per-run-results}", r"\resizebox{\textwidth}{!}{%", r"\begin{tabular}{lrrrrrrrrrr}", r"\toprule",
                r"Group & Seed & Clean & Both & Disagr. & Same wrong & B & R & E & Train (s) & Observed MiB \\", r"\midrule"])
    for row in per_run.itertuples():
        if row.seed != SEEDS[0] and row.group == GROUPS[0]:
            tex.append(r"\midrule")
        values = [display_number(getattr(row, metric + '_pct')) for metric in METRICS]
        values += [display_number(row.training_seconds), display_number(row.peak_memory_bytes/2**20)]
        tex.append(f"{row.group} & {row.seed} & " + " & ".join(values) + r" \\")
    tex.extend([r"\bottomrule", r"\end{tabular}", "}", r"\end{table*}", "}"])
    return "\n".join(narrative) + "\n", pd.DataFrame(claims), "\n".join(tex) + "\n"


def build(root, results, runs_root):
    lock, tables, records, audit = audit_inputs(root, results, runs_root)
    narrative, claims, tex = make_outputs(tables, records, lock, audit)
    # All source reads and validations completed above. No failure can leave a
    # believable partial numeric narrative generated from an incomplete grid.
    for run_id, record in records.items():
        compact = results / "runs" / run_id
        compact.mkdir(parents=True, exist_ok=True)
        for key in ["metadata", "augmentations", "config"]:
            (compact / f"{key}.json").write_text(json.dumps(record[key], indent=2, sort_keys=True) + "\n", encoding="utf-8")
        record["epochs"].to_csv(compact / "epochs.csv", index=False)
    (root / "NARRATIVE_REPORT.md").write_text(narrative, encoding="utf-8")
    claims.to_csv(root / "research" / "claims_evidence.csv", index=False, float_format="%.10g")
    (root / "paper" / "generated_results.tex").write_text(tex, encoding="utf-8")
    (results / "run_audit.json").write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--results", type=Path, help="Default: PROJECT_ROOT/results")
    parser.add_argument("--runs-root", type=Path, help="Default: PROJECT_ROOT/runs")
    args = parser.parse_args()
    root = args.project_root.resolve()
    results = args.results.resolve() if args.results else root / "results"
    runs = args.runs_root.resolve() if args.runs_root else root / "runs"
    try:
        audit = build(root, results, runs)
    except (EvidenceError, OSError, KeyError, json.JSONDecodeError) as error:
        parser.exit(1, f"Evidence generation stopped: {error}\nNo replacement result values were invented.\n")
    print(json.dumps(audit, sort_keys=True))


if __name__ == "__main__":
    main()
