"""Does the current design contain the ambiguity we want to study?

For each true noise level nu we compare type posteriors from
  (a) joint inference over (theta, nu)  and  (b) type-only inference.
If they coincide, the robot's own noise never confuses teammate-type inference.

Run from the repo root:  python -m experiments.identifiability_check
"""
import numpy as np
from tests.test_belief import rollout

TYPES = ["nearest", "farthest", "fixed_order", "random"]
NUS = [0.0, 0.2, 0.4]
N = 100


def main():
    print("MAP type accuracy after 12 steps (joint | type-only), "
          "and max |joint - type-only| posterior gap")
    for nu in NUS:
        acc_j = acc_t = n = 0
        gap = 0.0
        for mate in TYPES:
            for seed in range(N):
                jb, tb = rollout(mate, nu, 0.2, 12, seed)
                pj, pt = jb.type_posterior(), tb.type_posterior()
                acc_j += max(pj, key=pj.get) == mate
                acc_t += max(pt, key=pt.get) == mate
                gap = max(gap, max(abs(pj[k] - pt[k]) for k in pj))
                n += 1
        print(f"nu={nu:.1f}:  joint {acc_j/n:.3f} | type-only {acc_t/n:.3f} | gap {gap:.1e}")


if __name__ == "__main__":
    main()
