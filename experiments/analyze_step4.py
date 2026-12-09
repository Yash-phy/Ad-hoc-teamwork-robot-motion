"""Run:  python -m experiments.analyze_step4"""
import numpy as np, pandas as pd

df = pd.read_csv("results/step4_main.csv")
order = ["oracle", "joint", "joint_nomask", "fixed_noise", "percep_trust", "type_only"]
rng = np.random.default_rng(0)


def paired(a, b, sub):
    key = ["mate", "seed"]
    x = (sub[sub.agent == a].sort_values(key).steps.values
         - sub[sub.agent == b].sort_values(key).steps.values)
    bs = [rng.choice(x, len(x)).mean() for _ in range(2000)]
    return x.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5)


def show(t, x): print(f"\n== {t} ==\n{x}")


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
