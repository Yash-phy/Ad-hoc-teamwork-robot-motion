"""Run:  python -m experiments.make_figure   (needs results/step3_main.csv)"""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("results/step3_main.csv")
order = ["oracle", "joint", "fixed_noise", "type_only"]
style = {"oracle": ("k", "--", "o"), "joint": ("C0", "-", "o"),
         "fixed_noise": ("C2", "-", "s"), "type_only": ("C3", "-", "^")}
fig, ax = plt.subplots(1, 2, figsize=(10, 4))

for a in order:
    g = df[df.agent == a].groupby("nu").steps
    m, se = g.mean(), g.std() / np.sqrt(g.count())
    c, ls, mk = style[a]
    ax[0].errorbar(m.index, m.values, 1.96 * se.values, color=c, ls=ls, marker=mk, capsize=3, label=a)
ax[0].set(xlabel="true robot slip rate ν", ylabel="steps to collect all items (lower = better)",
          title="Team performance (all teammate types)")
ax[0].legend()

f = df[(df.mate == "follower") & (df.agent != "oracle")]
for a in ["joint", "fixed_noise", "type_only"]:
    g = f[f.agent == a].groupby("nu").type_correct
    m, se = g.mean(), np.sqrt(g.mean() * (1 - g.mean()) / g.count())
    c, ls, mk = style[a]
    ax[1].errorbar(m.index, m.values, 1.96 * se.values, color=c, ls=ls, marker=mk, capsize=3, label=a)
ax[1].set(xlabel="true robot slip rate ν", ylabel="P(correct teammate type at episode end)",
          title="Identifying a position-reactive teammate (follower)", ylim=(-0.03, 1.05))
ax[1].legend()
plt.tight_layout()
plt.savefig("results/fig_main.png", dpi=150)
