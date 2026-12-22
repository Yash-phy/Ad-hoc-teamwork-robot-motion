"""Validate and summarize the Step 4 robustness experiments B and C.

Run from the repository root: python -m experiments.analyze_robustness
This validates the complete experiment design before reporting CSV summaries.
It does not rerun the simulations.
"""
from itertools import product

import numpy as np
import pandas as pd

MATES_B = ("nearest", "follower", "splitter", "random")
AGENTS_B = ("joint", "joint_nomask", "type_only", "percep_trust")
RHOS_B = (0.0, 0.2, 0.5, 0.8)
ITEM_COUNTS_B = (2, 4, 6)
SEEDS_B = range(40)
CONDITIONS_C = {
    "well_specified": ("nearest", "follower", "splitter", "random"),
    "nu_outside_grid": ("nearest", "follower", "splitter", "random"),
    "wrong_slip_mode": ("nearest", "follower", "splitter", "random"),
    "rho_underest": ("nearest", "follower", "splitter", "random"),
    "rho_overest": ("nearest", "follower", "splitter", "random"),
    "unseen_type": ("yielding", "farthest"),
}
AGENTS_C = ("oracle", "joint", "type_only", "percep_trust")
SEEDS_C = range(60)
COMMON_COLUMNS = ("steps", "type_correct", "map_type", "pos_err", "nu_mean")


def expected_keys_b():
    return pd.DataFrame(
        product(RHOS_B, ITEM_COUNTS_B, MATES_B, AGENTS_B, SEEDS_B),
        columns=("rho", "n_items", "mate", "agent", "seed"),
    )


def expected_keys_c():
    rows = (
        (condition, mate, agent, seed)
        for condition, mates in CONDITIONS_C.items()
        for mate, agent, seed in product(mates, AGENTS_C, SEEDS_C)
    )
    return pd.DataFrame(rows, columns=("cond", "mate", "agent", "seed"))


def validate_dataset(frame, label, key_columns, expected_keys):
    """Raise ValueError unless keys and core metrics match the design."""
    required = set(key_columns) | set(COMMON_COLUMNS)
    missing_columns = sorted(required - set(frame.columns))
    if missing_columns:
        raise ValueError(f"{label} is missing required columns: {missing_columns}")

    # Only joint filters estimate nu. Other agents intentionally leave nu_mean blank.
    noise_estimators = {"joint", "joint_nomask"} if label == "B" else {"joint"}
    checked = [column for column in required if column != "nu_mean"]
    if frame[checked].isna().any().any():
        raise ValueError(f"{label} contains missing values in required fields.")
    estimator_rows = frame["agent"].isin(noise_estimators)
    if frame.loc[estimator_rows, "nu_mean"].isna().any():
        raise ValueError(f"{label} has missing nu_mean values for a noise-estimating agent.")
    if frame.loc[~estimator_rows, "nu_mean"].notna().any():
        raise ValueError(f"{label} has nu_mean values for an agent that does not estimate noise.")

    if frame.duplicated(list(key_columns)).any():
        examples = frame.loc[
            frame.duplicated(list(key_columns), keep=False), list(key_columns)
        ].head()
        raise ValueError(
            f"{label} contains duplicate episode keys:\n{examples.to_string(index=False)}"
        )

    actual = set(map(tuple, frame[list(key_columns)].itertuples(index=False, name=None)))
    expected = set(map(tuple, expected_keys[list(key_columns)].itertuples(index=False, name=None)))
    missing, extra = expected - actual, actual - expected
    if missing or extra:
        raise ValueError(
            f"{label} episode keys do not match the experiment design: "
            f"{len(missing)} missing, {len(extra)} unexpected. "
            f"Missing examples: {list(missing)[:3]}; unexpected examples: {list(extra)[:3]}"
        )

    steps = pd.to_numeric(frame["steps"], errors="coerce")
    correct = pd.to_numeric(frame["type_correct"], errors="coerce")
    pos_err = pd.to_numeric(frame["pos_err"], errors="coerce")
    if steps.isna().any() or (steps <= 0).any() or (steps > 30).any():
        raise ValueError(f"{label} has invalid episode step counts.")
    if correct.isna().any() or not correct.isin((0, 1)).all():
        raise ValueError(f"{label} type_correct must contain only 0/1 values.")
    if pos_err.isna().any() or not np.isfinite(pos_err).all() or (pos_err < 0).any():
        raise ValueError(f"{label} has invalid position errors.")

    estimates = pd.to_numeric(frame.loc[estimator_rows, "nu_mean"], errors="coerce")
    if estimates.isna().any() or not np.isfinite(estimates).all():
        raise ValueError(f"{label} has non-finite noise estimates for an estimating agent.")
    return len(frame)


def mean_steps(frame, group_columns):
    return frame.groupby(list(group_columns))["steps"].mean().rename("mean_steps").reset_index()


def summarize_b(frame):
    by_rho = mean_steps(frame, ("rho", "agent"))
    # The findings compare item counts averaged across all four rho settings.
    by_items_all_rho = mean_steps(frame, ("n_items", "agent"))
    by_items_at_rho_02 = mean_steps(frame[frame["rho"] == 0.2], ("n_items", "agent"))
    return by_rho, by_items_all_rho, by_items_at_rho_02


def summarize_c(frame):
    means = mean_steps(frame, ("cond", "agent"))
    wide = means.pivot(index="cond", columns="agent", values="mean_steps")
    differences = pd.DataFrame({
        "joint-oracle": wide["joint"] - wide["oracle"],
        "percep_trust-joint": wide["percep_trust"] - wide["joint"],
        "type_only-joint": wide["type_only"] - wide["joint"],
    })
    return means, differences


def summarize_unseen_types(frame):
    unseen = frame[(frame["cond"] == "unseen_type") & (frame["agent"] == "joint")]
    return unseen.groupby(["mate", "map_type"]).size().rename("episodes").reset_index()


def main():
    b = pd.read_csv("results/step4_B.csv")
    c = pd.read_csv("results/step4_C.csv")
    n_b = validate_dataset(b, "B", ("rho", "n_items", "mate", "agent", "seed"), expected_keys_b())
    n_c = validate_dataset(c, "C", ("cond", "mate", "agent", "seed"), expected_keys_c())
    print(f"validation: B={n_b:,} episodes (complete design), C={n_c:,} episodes (complete design) -> OK\n")

    b_rho, b_items_all_rho, b_items_rho_02 = summarize_b(b)
    print("B. Sensitivity: mean completion steps by perception noise")
    print(b_rho.pivot(index="rho", columns="agent", values="mean_steps")
          .reindex(columns=AGENTS_B).round(3).to_string())
    print("\nB. Mean completion steps by number of items (averaged across all rho)")
    print(b_items_all_rho.pivot(index="n_items", columns="agent", values="mean_steps")
          .reindex(columns=AGENTS_B).round(3).to_string())
    print("\nB. Mean completion steps by number of items at rho=0.2")
    print(b_items_rho_02.pivot(index="n_items", columns="agent", values="mean_steps")
          .reindex(columns=AGENTS_B).round(3).to_string())

    rho_wide = b_rho.pivot(index="rho", columns="agent", values="mean_steps")
    print("\nB. Joint advantage over perception-trusting baseline (steps)")
    for rho in (0.2, 0.5, 0.8):
        print(f"rho={rho:.1f}: {rho_wide.loc[rho, 'percep_trust'] - rho_wide.loc[rho, 'joint']:.3f}")
    item_wide = b_items_all_rho.pivot(index="n_items", columns="agent", values="mean_steps")
    print("\nB. Joint advantage over type-only and item-mask gain (steps; averaged across rho)")
    for count in ITEM_COUNTS_B:
        adv = item_wide.loc[count, "type_only"] - item_wide.loc[count, "joint"]
        mask = item_wide.loc[count, "joint_nomask"] - item_wide.loc[count, "joint"]
        print(f"items={count}: vs type_only={adv:.3f}; item-mask gain={mask:.3f}")

    c_means, c_diffs = summarize_c(c)
    print("\nC. Mean completion steps by model condition")
    print(c_means.pivot(index="cond", columns="agent", values="mean_steps")
          .reindex(index=list(CONDITIONS_C), columns=AGENTS_C).round(3).to_string())
    print("\nC. Baseline contrasts (positive values favour joint over baselines)")
    print(c_diffs.round(3).to_string())
    print("\nC. Unseen teammate: joint-agent MAP type counts")
    print(summarize_unseen_types(c).to_string(index=False))


if __name__ == "__main__":
    main()
