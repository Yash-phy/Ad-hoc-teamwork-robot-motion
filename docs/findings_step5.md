# Step 5a: time-resolved identification (100 paired episodes per cell, rho = 0.2)

Metric: posterior mass on the TRUE type after step t (p@t), and share of episodes where it
ever reaches 0.9 ("identified"). Full table: results/step5_time_resolved.txt.
At each plotted or tabulated step, the mean is computed over episodes that have a recorded posterior at that step; episodes that have already terminated do not contribute, so the sample count can decrease over time. The time-resolved means and figure intervals are descriptive, not paired-bootstrap estimates.
Sanity check: step counts are identical to the Step 4 run (diagnostics consume no RNG).

follower, nu = 0.3        p@3   p@6   p@9   identified
  joint                   0.83  0.96  0.98   98%
  joint_nomask            0.83  0.96  0.98   99%
  fixed_noise             0.82  0.96  0.98   98%
  percep_trust            0.75  0.68  0.49   87%
  type_only               0.69  0.56  0.34   76%

 * For agents that dead-reckon, MORE evidence makes the belief WORSE over time (drift makes
   the teammate look like a different type). The joint filter gets better with evidence.
 * Even at nu = 0, percep_trust degrades (0.74 -> 0.49) because rho = 0.2 alone causes drift.
 * splitter / nearest: all agents sit at p@9 = 0.83-0.89 and ~75-80% "identified", including
   at nu = 0. This confusion is intrinsic to the type library (splitter often looks like
   nearest), not caused by noise. Do not attribute it to the method.
 * random: trivially identified (p@6 >= 0.98) by everyone.
