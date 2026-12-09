"""Time-resolved identification metrics.  Run:  python -m experiments.analyze_step5

 * p_true@t : posterior mass on the TRUE type after step t (carried forward
              if the episode ended earlier, i.e. the last belief is kept)
 * t90      : first step at which p_true >= 0.9 (censored: counted as 'never')
"""
import numpy as np, pandas as pd

df = pd.read_csv("results/step5_main.csv")
old = pd.read_csv("results/step4_main.csv")
assert np.allclose(df.steps.values, old.steps.values), "runs should be identical"
traj = df.ptrue_traj.apply(lambda s: np.array([float(x) for x in s.split(";")]))
for t in (3, 6, 9):
    df[f"p@{t}"] = traj.apply(lambda a: a[min(t, len(a)) - 1])
df["t90"] = traj.apply(lambda a: next((i + 1 for i, x in enumerate(a) if x >= 0.9), np.nan))
agents = ["joint", "joint_nomask", "fixed_noise", "percep_trust", "type_only"]
nz = df[df.agent.isin(agents)]

print("sanity: step counts identical to Step 4 run -> OK\n")
for m in ["nearest", "follower", "splitter", "random"]:
    for nu in (0.0, 0.3):
        g = nz[(nz.mate == m) & (nz.nu == nu)]
        print(f"-- teammate={m:9s} nu={nu}")
        t = g.groupby("agent")[["p@3", "p@6", "p@9"]].mean().loc[agents].round(2)
        t["identified(%)"] = (g.groupby("agent").t90.apply(lambda x: x.notna().mean()).loc[agents] * 100).round(0)
        t["median t90"] = g.groupby("agent").t90.median().loc[agents]
        print(t.to_string())
