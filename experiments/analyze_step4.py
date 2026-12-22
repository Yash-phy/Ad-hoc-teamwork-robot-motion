"""Run: python -m experiments.analyze_step4"""
import numpy as np
import pandas as pd

order = ["oracle", "joint", "joint_nomask", "fixed_noise", "percep_trust", "type_only"]
rng = np.random.default_rng(0)


def paired_differences(a, b, sub):
    """Return paired step differences (a - b), matched by teammate and seed."""
    keys = ["mate", "seed"]
    required = set(keys + ["agent", "steps"])
    missing = sorted(required - set(sub.columns))
    if missing:
        raise ValueError(f"Paired comparison data is missing columns: {missing}")

    left = sub.loc[sub.agent == a, keys + ["steps"]].copy()
    right = sub.loc[sub.agent == b, keys + ["steps"]].copy()
    for label, frame in ((a, left), (b, right)):
        if frame[keys].isna().any().any():
            raise ValueError(f"{label} contains null paired episode keys.")
        if frame.duplicated(keys).any():
            raise ValueError(f"{label} contains duplicate paired episode keys.")

    merged = left.merge(
        right, on=keys, how="outer", suffixes=("_a", "_b"),
        indicator=True, validate="one_to_one",
    )
    unmatched = merged[merged["_merge"] != "both"]
    if not unmatched.empty:
        raise ValueError(
            f"Paired episodes differ between {a} and {b}; "
            f"{len(unmatched)} unmatched keys."
        )
    if merged[["steps_a", "steps_b"]].isna().any().any():
        raise ValueError("Paired comparison contains missing step values.")
    return (merged["steps_a"] - merged["steps_b"]).to_numpy(dtype=float)


def paired(a, b, sub):
    """Mean paired difference and percentile bootstrap 95% interval."""
    x = paired_differences(a, b, sub)
    if len(x) == 0:
        raise ValueError(f"No paired episodes available for {a} and {b}.")
    bs = [rng.choice(x, len(x), replace=True).mean() for _ in range(2000)]
    return x.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5)


def main():
    df = pd.read_csv("results/step4_main.csv")

    def show(t, x):
        print(f"\n== {t} ==\n{x}")
    
    
    show("Mean steps (lower = better), all teammate types",
         df.pivot_table(index="nu", columns="agent", values="steps")[order].round(2))
    nz = df[df.agent != "oracle"]
    o2 = [a for a in order if a != "oracle"]
    show("MAP type accuracy (all types)", nz.pivot_table(index="nu", columns="agent", values="type_correct")[o2].round(3))
    for m in ["nearest", "follower", "splitter", "random"]:
        show(f"MAP type accuracy, teammate={m}",
             nz[nz.mate == m].pivot_table(index="nu", columns="agent", values="type_correct")[o2].round(2))
    show("Mean position error (cells)", nz.pivot_table(index="nu", columns="agent", values="pos_err")[o2].round(2))
    show("Joint: final posterior-mean nu", df[df.agent == "joint"].groupby("nu").nu_mean.mean().round(3))
    for a, lab in [("type_only", "type_only - joint"), ("percep_trust", "percep_trust - joint"),
                   ("joint_nomask", "joint_nomask - joint"), ("fixed_noise", "fixed_noise - joint"),
                   ("joint", "joint - oracle")]:
        b = "oracle" if a == "joint" else "joint"
        print(f"\n== Paired steps diff, {lab} (+ => second agent better), 95% CI ==")
        for nu in sorted(df.nu.unique()):
            m, lo, hi = paired(a, b, df[df.nu == nu])
            print(f"nu={nu}: {m:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    


if __name__ == "__main__":
    main()
