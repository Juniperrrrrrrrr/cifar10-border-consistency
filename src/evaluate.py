"""Evaluate paired input fills and recompute metrics from auditable predictions."""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import os
from pathlib import Path
import time

import numpy as np
import pandas as pd

COLUMNS = ["run_id", "group", "seed", "image_id", "label", "dx", "dy", "fill", "pred"]
EVAL_SHIFTS = [(dx, dy) for k in (1, 2, 4)
               for dx, dy in ((-k, 0), (k, 0), (0, -k), (0, k))]
PROJECT_ROOT = Path(__file__).resolve().parents[1]


def direction(dx: int, dy: int) -> str:
    return "right" if dx > 0 else "left" if dx < 0 else "down" if dy > 0 else "up"


def _pair_metrics(pairs: pd.DataFrame) -> dict:
    y, b, r, e = (pairs[col].to_numpy() for col in ("label", "B", "R", "E"))
    values = {
        "both_correct_accuracy": float(np.mean((b == y) & (r == y))),
        "disagreement_rate": float(np.mean(b != r)),
        "same_wrong_rate": float(np.mean((b == r) & (b != y))),
        "accuracy_B": float(np.mean(b == y)),
        "accuracy_R": float(np.mean(r == y)),
        "accuracy_E": float(np.mean(e == y)),
        "n_pairs": int(len(pairs)),
    }
    if not np.isclose(sum(values[k] for k in
                          ("both_correct_accuracy", "disagreement_rate", "same_wrong_rate")), 1.0,
                      rtol=0.0, atol=1e-12):
        raise AssertionError("The paired outcome partition does not sum to one.")
    return values


def metrics_from_frame(frame: pd.DataFrame, require_full_grid: bool = False) -> dict:
    """Return rates in [0,1], equally weighting observed image/shift pairs.

    Every shifted observation must have B, R and E predictions with matching
    labels. With require_full_grid=True every image must have all twelve
    registered shifts, plus one clean prediction. No training data are read.
    """
    missing = set(COLUMNS) - set(frame.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if frame.empty or frame[COLUMNS].isna().any().any():
        raise ValueError("Predictions must be nonempty and have no missing values.")
    df = frame[COLUMNS].copy()
    for col in ("seed", "image_id", "label", "dx", "dy", "pred"):
        numeric = pd.to_numeric(df[col], errors="raise")
        if not np.all(np.isfinite(numeric)) or not np.all(numeric == np.floor(numeric)):
            raise ValueError(f"{col} must contain finite integers.")
        df[col] = numeric.astype(np.int64)
    if any(df[col].nunique() != 1 for col in ("run_id", "group", "seed")):
        raise ValueError("metrics_from_frame accepts exactly one run/group/seed.")
    if not df["fill"].isin(["clean", "B", "R", "E"]).all():
        raise ValueError("Unknown fill mode.")
    if not df["label"].between(0, 9).all() or not df["pred"].between(0, 9).all():
        raise ValueError("CIFAR-10 labels and predictions must be in [0,9].")
    if (df["image_id"] < 0).any():
        raise ValueError("image_id must be nonnegative.")
    keys = ["image_id", "dx", "dy", "fill"]
    if df.duplicated(keys).any():
        raise ValueError("Duplicate image/shift/fill prediction keys.")
    if df.groupby("image_id")["label"].nunique().ne(1).any():
        raise ValueError("A single image has inconsistent true labels.")
    clean = df.loc[df["fill"].eq("clean")]
    shifted = df.loc[~df["fill"].eq("clean")]
    if clean.empty or shifted.empty:
        raise ValueError("Both clean and shifted predictions are required.")
    if clean[["dx", "dy"]].ne(0).any().any():
        raise ValueError("Clean predictions must have zero displacement.")
    observed = set(map(tuple, shifted[["dx", "dy"]].to_numpy()))
    if not observed.issubset(set(EVAL_SHIFTS)):
        raise ValueError("Unexpected test displacement.")
    if set(clean["image_id"]) != set(shifted["image_id"]):
        raise ValueError("Clean and shifted image sets differ.")
    pair_keys = ["image_id", "dx", "dy"]
    counts = shifted.groupby(pair_keys)["fill"].nunique()
    if counts.ne(3).any():
        raise ValueError("Each shifted pair must include exactly B, R and E.")
    if require_full_grid:
        n_images = len(clean)
        if (len(df) != n_images * 37 or len(counts) != n_images * 12
                or shifted.groupby("image_id").size().ne(36).any()
                or observed != set(EVAL_SHIFTS)):
            raise ValueError("Incomplete twelve-shift evaluation grid.")
    # Label identity was checked before pivoting, so alignment cannot hide a
    # label mismatch or silently discard a missing branch.
    pairs = shifted.pivot(index=pair_keys, columns="fill", values="pred").reset_index()
    labels = df[["image_id", "label"]].drop_duplicates().set_index("image_id")["label"]
    pairs["label"] = pairs["image_id"].map(labels)
    pairs["magnitude"] = pairs["dx"].abs() + pairs["dy"].abs()
    pairs["direction"] = [direction(dx, dy) for dx, dy in zip(pairs.dx, pairs.dy)]
    overall = _pair_metrics(pairs)
    overall["clean_accuracy"] = float(np.mean(clean.pred.to_numpy() == clean.label.to_numpy()))
    result = {
        "run_id": str(df["run_id"].iloc[0]),
        "group": str(df["group"].iloc[0]),
        "seed": int(df["seed"].iloc[0]),
        "overall": overall,
        "by_magnitude": [{"magnitude": int(k), **_pair_metrics(g)}
                         for k, g in pairs.groupby("magnitude", sort=True)],
        "by_direction": [{"direction": str(k), **_pair_metrics(g)}
                         for k, g in pairs.groupby("direction", sort=True)],
        "accuracy_by_fill": {f: overall[f"accuracy_{f}"] for f in ("B", "R", "E")},
        "integrity": {
            "n_images": int(len(clean)), "n_rows": int(len(df)),
            "n_pairs": int(len(pairs)), "n_shifted_inputs": int(len(shifted)),
            "full_grid_required": require_full_grid,
            "partition_sum": float(sum(overall[k] for k in
                                       ("disagreement_rate", "both_correct_accuracy", "same_wrong_rate"))),
        },
    }
    return result


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()



def load_protocol_lock(project_root: Path | None = None) -> dict:
    """Require an explicitly locked final-test protocol, not just a file."""
    root = PROJECT_ROOT if project_root is None else Path(project_root)
    path = root / "research" / "protocol_lock.json"
    if not path.is_file():
        raise RuntimeError("Final test access requires research/protocol_lock.json.")
    lock = json.loads(path.read_text(encoding="utf-8"))
    if lock.get("locked") is not True:
        raise RuntimeError("Final test access requires locked == true.")
    if not isinstance(lock.get("configs"), list) or not lock["configs"]:
        raise RuntimeError("The locked protocol must enumerate registered config files.")
    return lock


def validate_registered_checkpoint(state: dict, lock: dict, project_root: Path | None = None) -> str:
    """Bind final test access to a complete, registered checkpoint config."""
    root = PROJECT_ROOT if project_root is None else Path(project_root)
    config = state.get("config")
    if not isinstance(config, dict):
        raise RuntimeError("Checkpoint has no training config.")
    for field in ["run_id", "group", "seed", "epochs"]:
        if field not in config:
            raise RuntimeError(f"Checkpoint config lacks {field}.")
    if config["group"] != state.get("group") or int(config["seed"]) != int(state.get("seed", -1)):
        raise RuntimeError("Checkpoint group/seed disagree with its config.")
    registered = []
    for config_path in lock["configs"]:
        path = Path(config_path)
        if not path.is_absolute():
            path = root / path
        registered.append(json.loads(path.read_text(encoding="utf-8")))
    if not any(config == candidate for candidate in registered):
        raise RuntimeError("Checkpoint config does not match any locked registered config.")
    if int(state.get("epoch", -1)) != int(config["epochs"]) or int(config["epochs"]) < 1:
        raise RuntimeError("Final test requires the last registered training epoch checkpoint.")
    if config.get("max_steps"):
        raise RuntimeError("Truncated smoke configurations cannot enter the final test.")
    return str(config["run_id"])


def evaluate(args: argparse.Namespace) -> dict:
    """Load a checkpoint only after checking the final-test protocol gate."""
    locked_protocol = load_protocol_lock()
    lock = PROJECT_ROOT / "research" / "protocol_lock.json"
    if args.batch_size < 1:
        raise ValueError("batch-size must be positive")
    # Delay imports so prediction summaries and their unit tests need no device.
    import torch
    from torchvision.datasets import CIFAR10
    from .model import ResNet20
    from .transforms import normalize, shift_batch

    torch.set_num_threads(args.threads)
    checkpoint = Path(args.checkpoint).resolve()
    output = Path(args.output).resolve()
    if output.exists() and not args.overwrite:
        raise FileExistsError(f"Refusing to replace predictions without --overwrite: {output}")
    state = torch.load(checkpoint, map_location="cpu", weights_only=False)
    run_id = validate_registered_checkpoint(state, locked_protocol)
    model = ResNet20()
    model.load_state_dict(state["model"])
    device = torch.device(args.device)
    model.to(device).eval()
    dataset = CIFAR10(root=str(args.data_root), train=False, download=False)
    image_ids = np.arange(len(dataset), dtype=np.int64)
    mean, std = state["mean"], state["std"]
    group, seed = str(state["group"]), int(state["seed"])
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(output.name + f".tmp-{os.getpid()}")
    opener = gzip.open if output.name.endswith(".gz") else open
    start = time.perf_counter()
    try:
        with opener(temporary, "wt", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(COLUMNS)
            with torch.inference_mode():
                for offset in range(0, len(image_ids), args.batch_size):
                    ids = image_ids[offset:offset + args.batch_size]
                    labels = np.asarray(dataset.targets, dtype=np.int64)[ids]
                    batch = torch.from_numpy(dataset.data[ids].copy()).permute(0, 3, 1, 2)
                    batch = batch.to(device=device, dtype=torch.float32) / 255.0
                    settings = [(0, 0, "clean")] + [
                        (dx, dy, fill) for dx, dy in EVAL_SHIFTS for fill in ("B", "R", "E")]
                    for dx, dy, fill in settings:
                        view = batch if fill == "clean" else shift_batch(batch, dx, dy, fill)
                        pred = model(normalize(view, mean, std)).argmax(1).cpu().numpy()
                        writer.writerows((run_id, group, seed, int(idx), int(y), dx, dy, fill, int(p))
                                         for idx, y, p in zip(ids, labels, pred))
                    print(json.dumps({"run_id": run_id, "evaluated_images": min(offset + len(ids), len(image_ids)),
                                      "total_images": len(image_ids)}, sort_keys=True), flush=True)
        elapsed = time.perf_counter() - start
        frame = pd.read_csv(temporary, compression="gzip" if output.name.endswith(".gz") else None)
        summary = metrics_from_frame(frame, require_full_grid=True)
        os.replace(temporary, output)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise
    summary["provenance"] = {
        "split": "test", "checkpoint_sha256": _sha256(checkpoint),
        "predictions_sha256": _sha256(output), "evaluation_seconds": elapsed,
        "device": str(device),
        "protocol_lock_sha256": _sha256(lock) if lock.exists() else None,
        "inputs_per_image": 37,
    }
    summary_path = output.with_name(output.name.removesuffix(".csv.gz").removesuffix(".csv") + ".json")
    temp_json = summary_path.with_suffix(".json.tmp")
    temp_json.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temp_json, summary_path)
    print(json.dumps(summary, sort_keys=True), flush=True)
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--batch-size", type=int, default=500)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--data-root", type=Path, default=PROJECT_ROOT / "data")
    parser.add_argument("--overwrite", action="store_true")
    evaluate(parser.parse_args())


if __name__ == "__main__":
    main()
