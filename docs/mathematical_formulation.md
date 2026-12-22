# Joint belief update: mathematical clarification

This note makes explicit the likelihood and observation terms used by the position-aware
filter described in the project report.

## Belief state

The latent state is the robot's true position (x), teammate type (	heta), and robot
execution-noise parameter (
u):

$$
b_t(x,\theta,\nu)
= P(x_t=x,\theta,\nu\mid h_t),
$$

where (h_t) denotes the robot's observation-action history. The teammate type and
noise parameter are treated as fixed during an episode.

## Motion and teammate observations

Let (u_t) be the commanded robot action, (a_t) its executed action, and (o_t)
the robot's noisy perception of that executed action. Let (x') be the next robot
position. The filter uses:

- (P(a\mid u_t,\nu)): execution model;
- (P(o_t\mid a,\rho)): self-perception model;
- (P(x'\mid x,a)): robot motion transition;
- (L_t(\theta\mid x)=P(y_{t+1}^{\mathrm{mate}}\mid x,\theta,h_t)): likelihood of
  the observed teammate movement, conditioned on the hypothesised robot position
  and teammate type.

The unnormalised posterior before item-based localisation is therefore

$$
\tilde b_{t+1}(x',\theta,\nu)
=
\sum_x b_t(x,\theta,\nu)L_t(\theta\mid x)
\sum_a P(a\mid u_t,\nu)
P(o_t\mid a,\rho)P(x'\mid x,a).
$$

This expression marginalises over the unobserved executed action and previous
robot position. The teammate likelihood is evaluated using the previous observation
and the hypothesised robot position because reactive teammate policies depend on
the robot's true position.

## Item-pickup observation constraint

The implementation optionally applies an additional environment-specific factor
(M_t(x')\in\{0,1\}):

$$
\tilde b^{\,\mathrm{mask}}_{t+1}(x',\theta,\nu)
=
M_t(x')\tilde b_{t+1}(x',\theta,\nu).
$$

In this grid world, if an item disappears and the teammate was not at that item's
cell, the robot must have collected it; the mask then restricts the robot to that
cell. If an item remains, the robot cannot be at that item's cell. This is extra
localisation information supplied by the simulator's item-pickup observation. It
is not a generic consequence of Bayesian motion filtering and should not be
assumed available in other environments.

The normalised posterior is

$$
b_{t+1}(x',\theta,\nu)
=
\frac{\tilde b^{\,\mathrm{mask}}_{t+1}(x',\theta,\nu)}
{\sum_{\bar x,\bar\theta,\bar\nu}
\tilde b^{\,\mathrm{mask}}_{t+1}(\bar x,\bar\theta,\bar\nu)}.
$$

When item masking is disabled, set (M_t(x')=1) for every position. If the
normalising constant is zero, the implementation raises
`ImpossibleObservationError` rather than silently retaining the previous belief.

## Implementation correspondence

The update is implemented in `ahtnoise/inference/pos_belief.py`:

- `_mate_lik` computes (L_t(\theta\mid x));
- `noise.realized_probs` and `self.O` supply the execution and perception terms;
- `self.T` supplies the deterministic grid transition (P(x'\mid x,a));
- `_item_mask` supplies (M_t(x'));
- `update` accumulates the unnormalised posterior and normalises it.

The filter is exact for the finite model represented by these factors and the
assumptions above; this does not imply that the model captures real robot dynamics.
