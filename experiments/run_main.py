"""Main comparison: oracle / joint / fixed-noise / type-only across nu and teammate types.

Paired design: every agent sees the same seeds (same layouts, same RNG streams
for the environment and the observation channel).

Run from the repo root:  python -m experiments.run_main [N_EPISODES]
Writes results/step4_main.csv
"""
import csv, os, sys, time
import numpy as np

from ahtnoise.runner import run_episode

RHO = 0.2
NUS = [0.0, 0.1, 0.2, 0.3, 0.4]
MATES = ["nearest", "follower", "splitter", "random"]

from experiments.zoo import zoo
AGENTS = zoo(["oracle", "joint", "joint_nomask", "fixed_noise", "type_only", "percep_trust"])


def main(n_episodes=40, out="results/step4_main.csv"):
    os.makedirs("results", exist_ok=True)
    rows, t0 = [], time.time()
    for nu in NUS:
        for mate in MATES:
            for name, fac in AGENTS.items():
                for seed in range(n_episodes):
                    r = run_episode(fac, mate, nu, RHO, seed)
                    rows.append(dict(agent=name, mate=mate, nu=nu, seed=seed, **r))
        print(f"nu={nu} done ({time.time()-t0:.0f}s)", flush=True)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 40,
         sys.argv[2] if len(sys.argv) > 2 else "results/step4_main.csv")
