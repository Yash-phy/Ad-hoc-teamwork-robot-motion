"""Run:  python -m experiments.make_figure4"""
import os\nimport numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("results/step4_main.csv")
style = {"oracle": ("k", "--", "o"), "joint": ("C0", "-", "o"), "joint_nomask": ("C9", "-", "D"),
         "fixed_noise": ("C2", ":", "s"), "percep_trust": ("C1", "-", "v"), "type_only": ("C3", "-", "^")}
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
for a, (c, ls, mk) in style.items():
    g = df[df.agent == a].groupby("nu").steps
    ax[0].errorbar(g.mean().index, g.mean().values, 1.96 * (g.std() / np.sqrt(g.count())).values,
                   color=c, ls=ls, marker=mk, capsize=2, label=a)
ax[0].set(xlabel="true slip rate ν (perception noise ρ = 0.2)", ylabel="steps to finish (lower = better)",
          title="Team performance")
ax[0].legend(fontsize=8)
f = df[(df.mate == "follower") & (df.agent != "oracle")]
for a, (c, ls, mk) in style.items():
    if a == "oracle": continue
    g = f[f.agent == a].groupby("nu").type_correct
    m = g.mean()
    ax[1].errorbar(m.index, m.values, 1.96 * np.sqrt(m * (1 - m) / g.count()).values,
                   color=c, ls=ls, marker=mk, capsize=2, label=a)
ax[1].set(xlabel="true slip rate ν", ylabel="P(correct type at episode end)", ylim=(-0.03, 1.05),
          title="Identifying a position-reactive teammate (follower)")
ax[1].legend(fontsize=8)
plt.tight_layout()\nos.makedirs("docs/figures", exist_ok=True)\nplt.savefig("docs/figures/fig_step4_performance_and_identification.png", dpi=150)
