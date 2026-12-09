"""Sanity check: does execution noise hurt a naive robot, and does the
teammate type change the outcome? (No inference yet -- that is Step 3.)

Run from the repo root:  python -m experiments.sanity_rollout
"""
import numpy as np

from ahtnoise.env import GridWorld, greedy_step, manhattan, STAY
from ahtnoise.teammates import make_library

NUS = [0.0, 0.1, 0.2, 0.3]
N_EPISODES = 300


def robot_nearest(state):
    """Naive robot: head for the nearest remaining item, ignore the teammate."""
    rem = state.remaining
    if not rem:
        return STAY
    tgt = min(rem, key=lambda ip: manhattan(state.robot, ip[1]))[1]
    return greedy_step(state.robot, tgt)


def run(mate_name, nu, seed):
    lib = make_library()
    env = GridWorld(size=7, n_items=4, max_steps=30, nu=nu,
                    teammate=lib[mate_name], seed=seed)
    s, total, done = env.reset(), 0, False
    while not done:
        s, r, done, _ = env.step(robot_nearest(s))
        total += r
    return total, s.t


def main():
    lib = make_library()
    print(f"{'teammate':<12}" + "".join(f"nu={nu:<4} items/steps   " for nu in NUS))
    for name in lib:
        row = f"{name:<12}"
        for nu in NUS:
            res = np.array([run(name, nu, seed) for seed in range(N_EPISODES)])
            row += f"{res[:,0].mean():5.2f}/{res[:,1].mean():5.1f}        "
        print(row)


if __name__ == "__main__":
    main()
