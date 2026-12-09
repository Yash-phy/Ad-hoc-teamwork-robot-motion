"""Sensitivity (B) and misspecification (C) experiments.

Run:  python -m experiments.step4_robustness B   |   ... C
Writes results/step4_B.csv / results/step4_C.csv
"""
import csv, sys, time
from experiments.zoo import zoo
from ahtnoise.runner import run_episode

MATES = ["nearest", "follower", "splitter", "random"]


def write(rows, path):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)


def exp_B(n=40):
    agents = zoo(["joint", "joint_nomask", "type_only", "percep_trust"])
    rows, t0 = [], time.time()
    for rho in (0.0, 0.2, 0.5, 0.8):
        for n_items in (2, 4, 6):
            for mate in MATES:
                for name, fac in agents.items():
                    for seed in range(n):
                        r = run_episode(fac, mate, 0.3, rho, seed, n_items=n_items)
                        rows.append(dict(rho=rho, n_items=n_items, mate=mate, agent=name, seed=seed, **r))
        print(f"rho={rho} done ({time.time()-t0:.0f}s)", flush=True)
    write(rows, "results/step4_B.csv")


CONDS = [  # name, true nu, true rho, env noise mode, assumed mode, assumed rho, mates
    ("well_specified",  0.3, 0.2, "random", "random", 0.2, MATES),
    ("nu_outside_grid", 0.6, 0.2, "random", "random", 0.2, MATES),
    ("wrong_slip_mode", 0.3, 0.2, "stay",   "random", 0.2, MATES),
    ("rho_underest",    0.3, 0.5, "random", "random", 0.2, MATES),
    ("rho_overest",     0.3, 0.2, "random", "random", 0.5, MATES),
    ("unseen_type",     0.3, 0.2, "random", "random", 0.2, ["yielding", "farthest"]),
]


def exp_C(n=60):
    agents = zoo(["oracle", "joint", "type_only", "percep_trust"])
    rows, t0 = [], time.time()
    for cond, nu, rho, emode, amode, arho, mates in CONDS:
        for mate in mates:
            for name, fac in agents.items():
                for seed in range(n):
                    r = run_episode(fac, mate, nu, rho, seed, env_noise_mode=emode,
                                    agent_noise_mode=amode, agent_rho=arho)
                    rows.append(dict(cond=cond, mate=mate, agent=name, seed=seed, **r))
        print(f"{cond} done ({time.time()-t0:.0f}s)", flush=True)
    write(rows, "results/step4_C.csv")


if __name__ == "__main__":
    {"B": exp_B, "C": exp_C}[sys.argv[1]]()
