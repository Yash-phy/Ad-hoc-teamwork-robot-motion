"""Summaries + paired bootstrap CIs from results/step3_main.csv.
Run:  python -m experiments.analyze"""
import numpy as np, pandas as pd

df = pd.read_csv("results/step3_main.csv")
order = ["oracle", "joint", "fixed_noise", "type_only"]
rng = np.random.default_rng(0)


def paired(a, b, sub):
    key = ["mate", "seed"]
    x = (sub[sub.agent == a].sort_values(key).steps.values
         - sub[sub.agent == b].sort_values(key).steps.values)
    bs = [rng.choice(x, len(x)).mean() for _ in range(2000)]
    return x.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5)


def show(title, t): print(f"\n== {title} ==\n{t}")


show("Mean steps to finish (lower = better), averaged over teammate types",
     df.pivot_table(index="nu", columns="agent", values="steps")[order].round(2))
show("Mean steps by teammate type at nu=0.3",
     df[df.nu == 0.3].pivot_table(index="mate", columns="agent", values="steps")[order].round(2))
nz = df[df.agent != "oracle"]
show("MAP type accuracy at episode end (all types)",
     nz.pivot_table(index="nu", columns="agent", values="type_correct").round(3))
for m in ["nearest", "yielding", "follower", "random"]:
    show(f"MAP type accuracy, teammate = {m}",
         nz[nz.mate == m].pivot_table(index="nu", columns="agent", values="type_correct").round(3))
show("Mean position error in cells (episode average)",
     nz.pivot_table(index="nu", columns="agent", values="pos_err").round(2))
show("Joint agent: final posterior-mean nu (true nu on the left)",
     df[df.agent == "joint"].groupby("nu").nu_mean.agg(["mean", "std"]).round(3))
for a, b, label in [("type_only", "joint", "type_only - joint (positive => joint better)"),
                    ("fixed_noise", "joint", "fixed_noise - joint (positive => joint better)"),
                    ("joint", "oracle", "joint - oracle (gap to upper bound)")]:
    print(f"\n== Paired diff in steps: {label}, 95% bootstrap CI ==")
    for nu in sorted(df.nu.unique()):
        m, lo, hi = paired(a, b, df[df.nu == nu])
        print(f"nu={nu}: {m:+.2f} [{lo:+.2f}, {hi:+.2f}]")
