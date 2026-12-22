# Claims and limitations (draft; update as experiments change)

## Claims the data support
C1. With a position-reactive teammate (follower), a robot that ignores its own motion error
    misidentifies the teammate: accuracy 0.98 -> 0.01 as nu goes 0 -> 0.4; time-resolved belief
    gets WORSE with more evidence (p@9 = 0.34 at nu = 0.3).

C2. Marginalising over own-position uncertainty (joint filter) restores follower identification
    (0.98-0.99 across the tested nu values). In the Step 4 main experiment, it reduces mean
    completion time by 3.96-5.58 steps (about 4.0-5.6) relative to type_only for nu >= 0.1;
    all four paired 95% bootstrap confidence intervals exclude zero. The earlier Step 3
    experiment reported a 3.6-5.4 step reduction; these ranges refer to different experiment
    datasets and should not be conflated.

C3. Against a stronger baseline (dead reckoning from perceived moves), the joint filter still
    wins on follower identification (0.98-0.99 vs 0.17-0.25) and reduces mean completion time
    by 2.06-5.03 steps (about 2.1-5.0) at rho = 0.2 for nu >= 0.1 in the Step 4 main experiment.

C4. The advantage survives moderate misspecification (nu outside the grid, wrong slip model,
    wrong rho, unseen teammate types), although it shrinks (e.g. +0.8 steps vs percep_trust for nu outside grid).

## Claims the data do NOT support
N1. Inferring nu matters: a fixed-nu filter is within ~0.5 steps; nu estimates are biased.
N2. "Novel method": the filter is a special case of an I-POMDP belief update.
N3. The effect holds for non-reactive teammates: it does not (b(theta,nu) factorises exactly).
N4. Generalisation to real robots, humans, continuous or larger worlds.
N5. That splitter/nearest confusion is caused by noise: it is intrinsic to the type library.
N6. That all of the planning gain comes from joint inference: ~2.4 of ~5 steps come from item-pickup
    position fixes, a feature of this toy world.

## Limitations to state in any write-up
 - Single 7x7 grid, 4 items, hand-coded teammates with eps = 0.05; well-specified except Step 4C.
 - ~100 paired episodes per cell; one parameter setting (rho = 0.2) in the main tables.
 - No learning: the planner is a hand-written best-response heuristic.
 - Literature search is partial; novelty of the question is unverified.

## Honest one-paragraph framing (draft abstract)
In ad hoc teamwork, a robot infers teammate types from observed behaviour. We study a simple failure
mode: when the robot's own motion is noisy and only noisily perceived, the deviations it sees in a
position-reactive teammate can be caused by its own error, and type inference that ignores this
degrades as more evidence arrives. In a small simulated grid world we compare a joint Bayes filter
over (own position, teammate type, slip rate) against type-only and dead-reckoning baselines. The joint
filter keeps identification near 0.98 where baselines fall to 0.01-0.25 and shortens task time by 2-5
steps; the benefit persists under moderate model misspecification. Inferring the slip rate itself adds
little, and part of the planning gain comes from item-pickup position fixes in our environment.
