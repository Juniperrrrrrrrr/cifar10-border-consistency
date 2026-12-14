#!/usr/bin/env python3
"""Render preregistered CIFAR-10 border examples using original test pixels.

Final-test access is gated by research/protocol_lock.json. Figure 1 uses image
ID 0 shifted right by four pixels. Figure 3 selects the first two candidates
per registered condition, seed 17, magnitude four, ordered by image ID then
alphabetic direction (down, left, right, up). No candidates are substituted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import numpy as np
import pandas as pd

from src.evaluate import load_protocol_lock, metrics_from_frame

CONDITIONS = [
    ("success", "JS both correct; CE not both correct"),
    ("regression", "CE both correct; JS not both correct"),
    ("same_wrong", "JS predicts the same wrong class"),
]
DIRECTION_ORDER = ["down", "left", "right", "up"]
CASE_COLUMNS = ["condition", "rank", "seed", "image_id", "direction", "dx", "dy", "label",
                "ce_clean", "js_clean", "ce_B", "ce_R", "js_B", "js_R"]


def _find_predictions(directory: Path, group: str) -> tuple[Path, pd.DataFrame]:
    matches = []
    for path in sorted(set(directory.glob("*.csv.gz")) | set(directory.glob("*.csv"))):
        first = pd.read_csv(path, nrows=1)
        if len(first) and str(first.iloc[0]["group"]) == group and int(first.iloc[0]["seed"]) == 17:
            matches.append(path)
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one seed-17 {group} prediction CSV, found {len(matches)}.")
    sidecar = matches[0].with_name(matches[0].name.removesuffix(".csv.gz").removesuffix(".csv") + ".json")
    evidence = json.loads(sidecar.read_text(encoding="utf-8")).get("provenance", {})
    if evidence.get("split") != "test" or evidence.get("predictions_sha256") != hashlib.sha256(matches[0].read_bytes()).hexdigest():
        raise ValueError("Figure cases require verified final-test prediction provenance.")
    frame = pd.read_csv(matches[0])
    metrics_from_frame(frame, require_full_grid=True)
    return matches[0], frame


def select_cases(ce: pd.DataFrame, js: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Select solely by registered class conditions, never by image appearance."""
    key = ["image_id", "dx", "dy"]
    if ce.group.nunique() != 1 or js.group.nunique() != 1:
        raise ValueError("Case selection needs one run per treatment.")
    if not ce.group.eq("Pair-CE").all() or not js.group.eq("Pair-JS").all():
        raise ValueError("Cases require Pair-CE and Pair-JS predictions.")
    if not ce.seed.eq(17).all() or not js.seed.eq(17).all():
        raise ValueError("Cases are preregistered for seed 17.")
    aligned_keys = ["image_id", "label", "dx", "dy", "fill"]
    ce_keys = ce[aligned_keys].sort_values(aligned_keys).reset_index(drop=True)
    js_keys = js[aligned_keys].sort_values(aligned_keys).reset_index(drop=True)
    if not ce_keys.equals(js_keys):
        raise ValueError("The CE and JS evaluation observations or labels do not match.")
    arms = []
    for arm, frame in [("ce", ce), ("js", js)]:
        subset = frame.loc[frame.dx.abs().add(frame.dy.abs()).eq(4) & frame.fill.isin(["B", "R"])]
        table = subset.pivot(index=key, columns="fill", values="pred").rename(
            columns={"B": arm + "_B", "R": arm + "_R"}).reset_index()
        arms.append(table)
    pairs = arms[0].merge(arms[1], on=key, validate="one_to_one")
    labels = ce[["image_id", "label"]].drop_duplicates().set_index("image_id")["label"]
    pairs["label"] = pairs.image_id.map(labels)
    for arm, frame in [("ce", ce), ("js", js)]:
        clean = frame.loc[frame.fill.eq("clean")].set_index("image_id")["pred"]
        pairs[arm + "_clean"] = pairs.image_id.map(clean)
    pairs["direction"] = np.select([pairs.dy.gt(0), pairs.dx.lt(0), pairs.dx.gt(0)],
                                    ["down", "left", "right"], default="up")
    pairs["direction_rank"] = pairs.direction.map({name: i for i, name in enumerate(DIRECTION_ORDER)})
    pairs = pairs.sort_values(["image_id", "direction_rank"]).reset_index(drop=True)
    ce_both = pairs.ce_B.eq(pairs.label) & pairs.ce_R.eq(pairs.label)
    js_both = pairs.js_B.eq(pairs.label) & pairs.js_R.eq(pairs.label)
    selectors = {
        "success": js_both & ~ce_both,
        "regression": ce_both & ~js_both,
        "same_wrong": pairs.js_B.eq(pairs.js_R) & pairs.js_B.ne(pairs.label),
    }
    rows, counts = [], {}
    for condition, _ in CONDITIONS:
        candidates = pairs.loc[selectors[condition]]
        counts[condition] = int(len(candidates))
        for rank, (_, record) in enumerate(candidates.head(2).iterrows(), start=1):
            rows.append({"condition": condition, "rank": rank, "seed": 17,
                         **{col: record[col] for col in CASE_COLUMNS if col not in ["condition", "rank", "seed"]}})
    return pd.DataFrame(rows, columns=CASE_COLUMNS), counts


def _border(axis, dx: int, dy: int) -> None:
    from matplotlib.patches import Rectangle
    color = "#dc3545"
    if dx > 0:
        bounds = (-0.5, -0.5, dx, 32)
    elif dx < 0:
        bounds = (31.5 + dx, -0.5, -dx, 32)
    elif dy > 0:
        bounds = (-0.5, -0.5, 32, dy)
    else:
        bounds = (-0.5, 31.5 + dy, 32, -dy)
    axis.add_patch(Rectangle(bounds[:2], bounds[2], bounds[3], fill=False,
                             edgecolor=color, linewidth=1.4, linestyle="--"))


def _image(axis, pixels, dx=0, dy=0):
    axis.imshow(pixels, interpolation="nearest", vmin=0, vmax=1)
    if dx or dy:
        _border(axis, dx, dy)
    axis.set_xticks([])
    axis.set_yticks([])
    for spine in axis.spines.values():
        spine.set_visible(False)


def _views(pixels, dx: int, dy: int) -> dict:
    # Use exactly the same tested transformation as model evaluation.
    import torch
    from src.transforms import shift_batch
    batch = torch.from_numpy(pixels.copy()).permute(2, 0, 1).unsqueeze(0).float() / 255.0
    return {"clean": batch[0].permute(1, 2, 0).numpy(),
            **{fill: shift_batch(batch, dx, dy, fill)[0].permute(1, 2, 0).numpy()
               for fill in ["B", "R", "E"]}}


def make_figures(predictions: Path, output: Path, data_root: Path) -> dict:
    lock = PROJECT_ROOT / "research" / "protocol_lock.json"
    # Parse the final-test lock before constructing the official dataset.
    lock_content = load_protocol_lock(PROJECT_ROOT)
    ce_path, ce = _find_predictions(predictions, "Pair-CE")
    js_path, js = _find_predictions(predictions, "Pair-JS")
    cases, counts = select_cases(ce, js)
    from torchvision.datasets import CIFAR10
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    dataset = CIFAR10(root=str(data_root), train=False, download=False)
    output.mkdir(parents=True, exist_ok=True)
    names = dataset.classes
    views = _views(dataset.data[0], 4, 0)
    fig, axes = plt.subplots(1, 4, figsize=(8.4, 2.6), constrained_layout=True)
    for axis, fill, title in zip(axes, ["clean", "B", "R", "E"],
                                 ["Original", "Black (B)", "Reflect (R)", "Replicate (E)"]):
        _image(axis, views[fill], 0 if fill == "clean" else 4, 0)
        axis.set_title(title, fontsize=10)
    fig.suptitle(f"CIFAR-10 test image 0 ({names[dataset.targets[0]]}); identical 4-pixel right shift", fontsize=11)
    fig.supxlabel("Dashed red rectangles mark the newly exposed four columns.", fontsize=9)
    fig.savefig(output / "figure1_borders.png", dpi=240)
    fig.savefig(output / "figure1_borders.pdf")
    plt.close(fig)

    # Each condition occupies a row of two Original/B/R triplets. Preserve
    # the registered two slots even when no qualifying candidate is available.
    # At CVPR full width this 12.6-inch canvas scales to approximately 0.54;
    # labels start at 13 points so the printed figure stays legible.
    fig, axes = plt.subplots(3, 6, figsize=(12.6, 7.7), constrained_layout=True)
    for condition_index, (condition, description) in enumerate(CONDITIONS):
        selected = cases.loc[cases.condition.eq(condition)]
        row = condition_index
        axes[row, 0].set_ylabel(condition.replace("_", " ").title(), fontsize=14, labelpad=10)
        for slot in range(2):
            first_col = slot * 3
            triplet = axes[row, first_col:first_col + 3]
            if slot >= len(selected):
                for axis in triplet:
                    axis.axis("off")
                triplet[1].text(.5, .5,
                                f"{condition.replace('_', ' ').title()} #{slot + 1} unavailable\n"
                                "No candidate satisfies\nthe registered condition.",
                                ha="center", va="center", fontsize=13,
                                transform=triplet[1].transAxes)
                continue
            record = selected.iloc[slot]
            image_id, label = int(record.image_id), int(record.label)
            if not (0 <= image_id < len(dataset)) or int(dataset.targets[image_id]) != label:
                raise ValueError("Saved case labels or IDs do not match the official CIFAR-10 test set.")
            dx, dy = int(record.dx), int(record.dy)
            current = _views(dataset.data[image_id], dx, dy)
            for local_col, fill in enumerate(["clean", "B", "R"]):
                axis = triplet[local_col]
                _image(axis, current[fill], 0 if fill == "clean" else dx, 0 if fill == "clean" else dy)
                axis.set_title("Original" if fill == "clean" else "Black (B)" if fill == "B" else "Reflect (R)", fontsize=13)
                if fill == "clean":
                    axis.set_xlabel(f"ID {image_id}; {record.direction} 4 px\nTrue: {names[label]} ({label})", fontsize=13)
                else:
                    ce_pred, js_pred = int(record["ce_" + fill]), int(record["js_" + fill])
                    axis.set_xlabel(f"CE: {names[ce_pred]} ({ce_pred})\nJS: {names[js_pred]} ({js_pred})", fontsize=13)
    fig.suptitle("Registered seed-17 examples: paired cross-entropy (CE) versus paired JS (JS)", fontsize=15)
    fig.supxlabel("Red dashed boxes mark exposed pixels. Selection: image ID, then down / left / right / up.\n"
                  "Success: JS both correct, CE not; regression: reverse; same wrong: JS agrees incorrectly.", fontsize=13)
    fig.savefig(output / "figure3_cases.png", dpi=200)
    fig.savefig(output / "figure3_cases.pdf")
    plt.close(fig)
    cases.to_csv(output / "cases.csv", index=False)
    report = {
        "figure1": {"image_id": 0, "dx": 4, "dy": 0, "label": int(dataset.targets[0]),
                    "interpolation": "nearest", "source": "Official CIFAR-10 test pixels"},
        "figure3": {"seed": 17, "magnitude": 4, "maximum_per_condition": 2,
                    "sort": ["image_id", DIRECTION_ORDER], "candidate_counts": counts,
                    "selected_cases": len(cases), "source_predictions": [ce_path.name, js_path.name],
                    "conditions": dict(CONDITIONS)},
        "protocol_lock": lock_content,
    }
    (output / "figures_provenance.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions", type=Path, default=PROJECT_ROOT / "results" / "predictions")
    parser.add_argument("--output", type=Path, default=PROJECT_ROOT / "results")
    parser.add_argument("--data-root", type=Path, default=PROJECT_ROOT / "data")
    args = parser.parse_args()
    print(json.dumps(make_figures(args.predictions, args.output, args.data_root), sort_keys=True))


if __name__ == "__main__":
    main()
