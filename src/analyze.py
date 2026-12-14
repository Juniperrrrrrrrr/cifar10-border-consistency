"""Rebuild tables, seed-paired differences and figures from saved predictions."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

from .evaluate import COLUMNS, PROJECT_ROOT, metrics_from_frame

RATE_METRICS = ["clean_accuracy", "both_correct_accuracy", "disagreement_rate", "same_wrong_rate",
                "accuracy_B", "accuracy_R", "accuracy_E"]
COST_KEYS = ["training_seconds", "peak_memory_bytes", "original_images_processed",
             "transformed_images_processed", "epochs", "device", "initialization_sha256"]
GROUP_ORDER = ["Black", "Reflect", "Pair-CE", "Pair-JS"]


def _pct_row(row: dict) -> dict:
    return {(key + "_pct" if key in RATE_METRICS else key):
            (100.0 * value if key in RATE_METRICS else value)
            for key, value in row.items()}


def _sample_signature(frame: pd.DataFrame) -> str:
    # Pair treatment effects only when all held-out observations are identical.
    keys = frame[["image_id", "label", "dx", "dy", "fill"]].sort_values(
        ["image_id", "dx", "dy", "fill"])
    return hashlib.sha256(keys.to_csv(index=False).encode("utf-8")).hexdigest()


def paired_statistics(summary: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Compute seed-level Pair-JS minus Pair-CE differences in percentage points.

    No independence is assumed between the twelve shifts of a single image.
    Sample standard deviations are over training seeds, never over shifts.
    """
    columns = ["seed", "run_id_ce", "run_id_js"] + [m + "_pp" for m in RATE_METRICS]
    delta_rows = []
    ce = summary.loc[summary.group.eq("Pair-CE")]
    js = summary.loc[summary.group.eq("Pair-JS")]
    if ce.seed.duplicated().any() or js.seed.duplicated().any():
        raise ValueError("Multiple runs for the same treatment and training seed.")
    for seed in sorted(set(ce.seed) & set(js.seed)):
        a = ce.loc[ce.seed.eq(seed)].iloc[0]
        b = js.loc[js.seed.eq(seed)].iloc[0]
        if a.sample_signature != b.sample_signature:
            raise ValueError(f"Unmatched prediction observations for seed {seed}.")
        row = {"seed": int(seed), "run_id_ce": a.run_id, "run_id_js": b.run_id}
        row.update({m + "_pp": float(b[m + "_pct"] - a[m + "_pct"]) for m in RATE_METRICS})
        delta_rows.append(row)
    deltas = pd.DataFrame(delta_rows, columns=columns)
    stats = pd.DataFrame([
        {"metric": m, "mean_pp": float(deltas[m + "_pp"].mean()),
         "sample_std_pp": float(deltas[m + "_pp"].std(ddof=1)), "n_seeds": len(deltas)}
        for m in RATE_METRICS
    ], columns=["metric", "mean_pp", "sample_std_pp", "n_seeds"])
    return deltas, stats


def _group_statistics(summary: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for group, frame in summary.groupby("group", sort=True):
        for metric in RATE_METRICS:
            values = frame[metric + "_pct"]
            rows.append({"group": group, "metric": metric, "mean_pct": values.mean(),
                         "sample_std_pct": values.std(ddof=1), "n_seeds": len(values)})
    return pd.DataFrame(rows)


def _plot_magnitude(magnitude: pd.DataFrame, destination: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.25), constrained_layout=True)
    colors = {"Black": "#555555", "Reflect": "#338855", "Pair-CE": "#3377bb", "Pair-JS": "#cc6611"}
    markers = {"Black": "o", "Reflect": "^", "Pair-CE": "s", "Pair-JS": "D"}
    styles = {"Black": "-", "Reflect": "--", "Pair-CE": "-.", "Pair-JS": ":"}
    for axis, metric, title in zip(axes, ["disagreement_rate", "both_correct_accuracy"],
                                   ["B/R disagreement", "B/R both correct"]):
        for group in GROUP_ORDER:
            selected = magnitude.loc[magnitude.group.eq(group)]
            if selected.empty:
                continue
            grouped = selected.groupby("magnitude")[metric + "_pct"]
            mean, sd = grouped.mean(), grouped.std(ddof=1)
            axis.errorbar(mean.index, mean.to_numpy(),
                          yerr=sd.fillna(0.0).to_numpy(), marker=markers[group], linestyle=styles[group], capsize=3,
                          label=group, color=colors[group], linewidth=1.5)
        axis.set(xlabel="Translation (pixels)", ylabel="B/R pairs (%)", title=title, xticks=[1, 2, 4])
        axis.grid(alpha=0.2)
    axes[1].legend(frameon=False, fontsize=8)
    fig.savefig(destination / "figure2_magnitude.pdf")
    fig.savefig(destination / "figure2_magnitude.png", dpi=200)
    plt.close(fig)


def analyze(predictions: Path, output: Path, runs_root: Path = PROJECT_ROOT / "runs",
            make_plot: bool = True) -> dict:
    """Rebuild every table without checkpoints or original image data.

    Cost metadata are read from local runs first, then the public compact
    results/runs evidence alongside results/predictions. Prediction CSVs, their
    evaluation sidecars, COST_KEYS and epoch_seconds are sufficient to rebuild
    all tables in a clean checkout; full training directories are optional.
    """
    files = sorted(set(predictions.glob("*.csv.gz")) | set(predictions.glob("*.csv")))
    if not files:
        raise FileNotFoundError(f"No prediction CSV files in {predictions}")
    rows, magnitude_rows, direction_rows, provenance = [], [], [], []
    seen = set()
    for path in files:
        sidecar_path = path.with_name(path.name.removesuffix(".csv.gz").removesuffix(".csv") + ".json")
        if not sidecar_path.is_file():
            raise ValueError(f"Final-test evaluation provenance is missing for {path.name}.")
        sidecar = json.loads(sidecar_path.read_text(encoding="utf-8"))
        evidence = sidecar.get("provenance", {})
        prediction_sha256 = hashlib.sha256(path.read_bytes()).hexdigest()
        if evidence.get("split") != "test":
            raise ValueError(f"Only final-test predictions may enter result tables: {path.name}.")
        if evidence.get("predictions_sha256") != prediction_sha256:
            raise ValueError(f"Prediction provenance checksum differs: {path.name}.")
        frame = pd.read_csv(path)
        result = metrics_from_frame(frame, require_full_grid=True)
        identity = (result["group"], result["seed"])
        if result["run_id"] in seen or any((r["group"], r["seed"]) == identity for r in rows):
            raise ValueError("Repeated run_id or group/seed in prediction directory.")
        seen.add(result["run_id"])
        base = {key: result[key] for key in ("run_id", "group", "seed")}
        row = {**base, **_pct_row(result["overall"]), **result["integrity"],
               "sample_signature": _sample_signature(frame)}
        metadata_path = runs_root / result["run_id"] / "metadata.json"
        if not metadata_path.is_file():
            metadata_path = predictions.parent / "runs" / result["run_id"] / "metadata.json"
        if metadata_path.is_file():
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            row.update({key: metadata.get(key) for key in COST_KEYS})
            durations = metadata.get("epoch_seconds", [])
            row["mean_epoch_seconds"] = float(np.mean(durations)) if durations else None
        else:
            row.update({key: None for key in COST_KEYS})
            row["mean_epoch_seconds"] = None
        row["metadata_available"] = metadata_path.is_file()
        rows.append(row)
        magnitude_rows.extend({**base, **_pct_row(item)} for item in result["by_magnitude"])
        direction_rows.extend({**base, **_pct_row(item)} for item in result["by_direction"])
        provenance.append({"run_id": result["run_id"], "prediction_file": path.name,
                           "prediction_sha256": prediction_sha256,
                           "metadata_available": metadata_path.is_file()})
    summary = pd.DataFrame(rows).sort_values(["group", "seed"])
    magnitude = pd.DataFrame(magnitude_rows).sort_values(["group", "seed", "magnitude"])
    directions = pd.DataFrame(direction_rows).sort_values(["group", "seed", "direction"])
    deltas, paired = paired_statistics(summary)
    groups = _group_statistics(summary)
    output.mkdir(parents=True, exist_ok=True)
    outputs = {
        "summary.csv": summary, "by_magnitude.csv": magnitude, "by_direction.csv": directions,
        "paired_deltas.csv": deltas, "paired_summary.csv": paired, "group_summary.csv": groups,
    }
    for filename, data in outputs.items():
        data.to_csv(output / filename, index=False, float_format="%.10g")
    # These paired differences retain their magnitude/direction conditioning;
    # they expose reversals that can be hidden by the overall mean.
    for name, data, condition in [("magnitude", magnitude, "magnitude"),
                                   ("direction", directions, "direction")]:
        ce = data.loc[data.group.eq("Pair-CE")]
        js = data.loc[data.group.eq("Pair-JS")]
        aligned = ce.merge(js, on=["seed", condition], suffixes=("_ce", "_js"), validate="one_to_one")
        condition_delta = aligned[["seed", condition]].copy()
        for metric in RATE_METRICS:
            if metric + "_pct_ce" in aligned:
                condition_delta[metric + "_pp"] = aligned[metric + "_pct_js"] - aligned[metric + "_pct_ce"]
        condition_delta.to_csv(output / f"paired_by_{name}.csv", index=False, float_format="%.10g")
    if make_plot:
        _plot_magnitude(magnitude, output)
    complete_seeds = set(summary.loc[summary.group.eq("Pair-CE"), "seed"]) == set(
        summary.loc[summary.group.eq("Pair-JS"), "seed"])
    report = {
        "source_predictions": provenance,
        "n_runs": len(summary), "n_paired_seeds": len(deltas),
        "paired_seed_sets_complete": complete_seeds,
        "units": {"*_pct": "percent", "*_pp": "percentage points"},
        "uncertainty": "Sample standard deviation over training seeds (ddof=1); undefined for one seed.",
        "figure2": {"source": "by_magnitude.csv", "error_bars": "sample standard deviation over seeds"},
    }
    (output / "analysis_provenance.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n",
                                                         encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--runs-root", type=Path, default=PROJECT_ROOT / "runs")
    parser.add_argument("--no-plot", action="store_true")
    args = parser.parse_args()
    print(json.dumps(analyze(args.predictions, args.output, args.runs_root, not args.no_plot), sort_keys=True))


if __name__ == "__main__":
    main()
