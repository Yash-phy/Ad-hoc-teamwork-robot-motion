# Findings, Step 4 (simulation only; 100 paired episodes per cell for A, 40-60 for B/C)

Type set: nearest, follower (reactive), splitter (reactive), random. 'yielding' dropped
(indistinguishable from nearest). Defaults: 7x7 grid, 4 items, rho = 0.2.

## A. Where does the gain come from? (steps to finish, nu = 0.3)
type_only 20.47 -> percep_trust 18.14 -> joint_nomask 17.82 -> joint 15.47 -> oracle 14.23
 * using the perceived move instead of the command:            -2.3 steps
 * probabilistic joint filtering (no item-pickup fixes):       -0.3 steps
 * item pickups as position fixes (mask):                      -2.4 steps  <- environment-specific
 * remaining gap to oracle:                                    +1.2 steps
Type IDENTIFICATION is a different story: for the follower, joint and joint_nomask
stay at 0.98-0.99 for all nu, while percep_trust is 0.17-0.25 and type_only collapses to 0.01.
=> marginalising over position uncertainty is what protects type inference;
   item-pickup localisation is what helps planning.
Joint inference over nu adds little over a fixed-nu filter (<= 0.46 steps, n.s. at nu 0.2-0.3).
Joint's nu estimate is biased toward the grid middle (true 0/.1/.2/.3/.4 -> .07/.17/.23/.27/.30).

## B. Sensitivity (nu = 0.3)
 * rho = 0 (perfect self-perception): joint = joint_nomask = percep_trust (13.68). There is
   nothing to disambiguate; the gain appears only when self-perception is noisy.
   (type_only is a strawman there: it ignores a perfect signal.)
 * Joint beats percep_trust by 3.04 / 4.01 / 4.03 steps at rho = 0.2 / 0.5 / 0.8.
 * More items shrink the advantage over type_only (5.8 -> 4.8 steps from 2 to 6 items) but
   joint stays ahead everywhere; item-mask benefit ~1.7-2.3 steps for all item counts.

## C. Misspecification (joint agent keeps its advantage over both baselines)
 condition          joint-oracle   percep_trust-joint   type_only-joint
 well specified        +1.09          +2.84               +5.03
 nu outside grid       +0.89          +0.80               +2.20
 wrong slip mode       +0.90          +3.25               +7.15
 rho underestimated    +2.13          +2.82               +3.98
 rho overestimated     +0.92          +3.00               +5.20
 unseen teammate type  +1.62          +2.22               +4.51

These are descriptive differences in mean completion steps over 60 episodes per cell. No paired confidence intervals or significance tests are reported for experiment C; the table supports a comparison of observed means, not an inferential claim.
Unseen types: 'yielding' is mapped to nearest (59/60), 'farthest' mostly to random (38/60).

## Caveats
 1. Splitter is identified only ~75% of the time at episode end, always confused with nearest.
    End-of-episode accuracy is a weak metric (little evidence is left when few items remain);
    use accuracy at fixed times and posterior mass on the true type over time.
 2. The item-pickup fixes are a property of this toy world; the paper must say so and show
    joint_nomask results next to joint.
 3. Everything is simulated with hand-coded teammates in a 7x7 grid; the agents' model class
    matches the generator except in section C.
 4. Novelty still unchecked: the literature gap table (Step 1) is not done.
