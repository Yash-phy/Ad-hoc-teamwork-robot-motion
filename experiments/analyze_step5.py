"""Time-resolved identification metrics with paired-run consistency checks.

Run: python -m experiments.analyze_step5

The Step 4 and Step 5 CSVs must contain exactly the same episodes. They are
matched by (agent, mate, nu, seed), not by incidental CSV row order.
"""
import numpy as np
import pandas as pd

KEYS = ["agent", "mate", "nu", "seed"]
SHARED_METRICS = ["steps", "type_correct", "map_type", "pos_err", "nu_mean"]


def validate_paired_runs(step5: pd.DataFrame, step4: pd.DataFrame) -> None:
    """Raise ValueError unless both files contain identical paired episodes."""
    required = set(KEYS + SHARED_METRICS)
    for label, frame in (("Step 5", step5), ("Step 4", step4)):
        missing = sorted(required - set(frame.columns))
        if missing:
            raise ValueError(f"{label} data is missing required columns: {missing}")
        if frame.duplicated(KEYS).any():
            examples = frame.loc[frame.duplicated(KEYS, keep=False), KEYS].head()
            raise ValueError(
                f"{label} data contains duplicate episode keys:\n{examples.to_string(index=False)}"
            )

    merged = step5[KEYS + SHARED_METRICS].merge(
        step4[KEYS + SHARED_METRICS],
        on=KEYS,
        how="outer",
        suffixes=("_step5", "_step4"),
        indicator=True,
        validate="one_to_one",
    )
    unmatched = merged[merged["_merge"] != "both"]
    if not unmatched.empty:
        raise ValueError(
            "Step 4 and Step 5 contain different episode keys. "
            f"Unmatched rows: {len(unmatched)}\n"
            f"{unmatched[KEYS + ['_merge']].head().to_string(index=False)}"
        )

    for metric in SHARED_METRICS:
        left, right = merged[f"{metric}_step5"], merged[f"{metric}_step4"]
        if pd.api.types.is_numeric_dtype(left) and pd.api.types.is_numeric_dtype(right):
            equal = np.isclose(left, right, rtol=1e-10, atol=1e-12, equal_nan=True)
        else:
            equal = left.eq(right) | (left.isna() & right.isna())
        if not np.all(equal):
            bad = merged.loc[~equal, KEYS + [f"{metric}_step5", f"{metric}_step4"]].head()
            raise ValueError(
                f"Step 4 and Step 5 disagree on '{metric}' for "
                f"{int((~equal).sum())} episodes:\n{bad.to_string(index=False)}"
            )


def main() -> None:
    df = pd.read_csv("results/step5_main.csv")
    old = pd.read_csv("results/step4_main.csv")
    validate_paired_runs(df, old)
    print("sanity: Step 4 and Step 5 episode keys and shared metrics match -> OK\n")

    traj = df.ptrue_traj.apply(lambda s: np.array([float(x) for x in s.split(";")]))
    for t in (3, 6, 9):
        df[f"p@{t}"] = traj.apply(lambda a: a[min(t, len(a)) - 1])
    df["t90"] = traj.apply(lambda a: next((i + 1 for i, x in enumerate(a) if x >= 0.9), np.nan))
    agents = ["joint", "joint_nomask", "fixed_noise", "percep_trust", "type_only"]
    nz = df[df.agent.isin(agents)]

    for m in ["nearest", "follower", "splitter", "random"]:
        for nu in (0.0, 0.3):
            g = nz[(nz.mate == m) & (nz.nu == nu)]
            print(f"-- teammate={m:9s} nu={nu}")
            t = g.groupby("agent")[["p@3", "p@6", "p@9"]].mean().loc[agents].round(2)
            t["identified(%)"] = (
                g.groupby("agent").t90.apply(lambda x: x.notna().mean()).loc[agents] * 100
            ).round(0)
            t["median t90"] = g.groupby("agent").t90.median().loc[agents]
            print(t.to_string())


if __name__ == "__main__":
    main()
