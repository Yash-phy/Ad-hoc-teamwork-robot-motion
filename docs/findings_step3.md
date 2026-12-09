# Findings so far (Step 3, simulation only)

Setup: 7x7 grid, 4 items, 30-step cap, rho = 0.2 (own-move perception noise),
slip mode "random", 100 paired episodes per (nu, teammate, agent) cell.
Teammates: nearest, yielding, follower (reactive), random.

## Result 0 (negative, first design)
With non-reactive teammates and exact teammate observations, b(theta, nu)
factorises exactly, so joint and type-only inference give the same type
posterior (max gap 4e-16). No ambiguity exists in that design.
See experiments/identifiability_check.py.

## Result 1: noise-unaware type inference breaks (H1 supported, for a position-reactive teammate)
Follower identification at episode end: 0.98 (nu=0) -> 0.32 (0.1) -> 0.09 (0.2) -> 0.01 (0.4).
Joint inference stays at 0.98.
Steps to finish, type_only - joint: +4.8 [4.2, 5.5] at nu=0.1; +5.4 [4.8, 6.0] at 0.2;
+4.9 [4.3, 5.5] at 0.3; +3.6 [3.1, 4.0] at 0.4 (95% paired bootstrap CIs).
At nu=0 type_only is marginally better: -0.09 [-0.16, -0.03].

## Result 2: joint inference recovers most, not all, of the oracle (H2 partly supported)
joint - oracle: +0.0 (nu=0), +0.5, +0.9, +1.2, +1.2 steps; CIs exclude 0 for nu >= 0.1.

## Result 3 (honest, mildly deflating): inferring nu adds little beyond modelling it
A filter with nu FIXED at 0.2 is within 0.5 steps of the joint agent at every nu
(CI includes 0 at nu = 0.2, 0.3). Most of the benefit comes from tracking own
position under motion error, not from learning nu.
Joint's posterior-mean nu is biased toward the middle of the grid:
true 0 / .1 / .2 / .3 / .4 -> 0.076 / 0.170 / 0.227 / 0.272 / 0.304.

## Result 4: the 'yielding' type is nearly indistinguishable from 'nearest'
Yielding identification accuracy is 0.15-0.23 for every agent, including nu=0.
The effect in Result 1 is driven by 'follower' (and no agent is hurt for
nearest/random). Either redesign the type set or say so explicitly.

## Threats to validity (must be addressed before any claim)
1. Baseline strength: type_only dead-reckons from commands and ignores both the
   perceived-move signal and item-pickup localisation. Add (a) a
   perception-trusting dead-reckoning baseline and (b) joint filter without the
   item-pickup mask, to separate where the gain comes from.
2. Well-specified model: agents' model class equals the true generator.
   Test misspecification (unseen teammate type, wrong slip mode, wrong rho).
3. Item pickups localise the robot; sweep n_items and rho.
4. Hand-coded teammates in one tiny domain; no claim beyond this.
5. nu is inside the filter's grid and prior; test true nu outside the grid.
