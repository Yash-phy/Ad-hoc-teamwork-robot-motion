"""Bayesian beliefs over the teammate type theta and robot noise level nu.

Evidence per step (all from the robot's point of view):
  * the teammate's next position (exact)  -> likelihood under each type
  * the robot's *perceived* realized move (noisy, see env.noise.obs_matrix)
    -> likelihood under each nu given the command that was sent
"""
import numpy as np

from ..env.noise import SlipNoise, obs_matrix, N_ACTIONS
from ..env.gridworld import move


def teammate_likelihood(teammate, state, next_mate, size) -> float:
    """P(observed next teammate position | state, type). Sums over all actions
    that lead to that position (handles wall-bumps where actions coincide)."""
    p = teammate.action_probs(state)
    return float(sum(p[a] for a in range(N_ACTIONS)
                     if move(state.mate, a, size) == next_mate))


def robot_obs_likelihoods(noise: SlipNoise, nu_grid, cmd, obs_real, rho):
    """Vector over nu_grid of P(perceived realized move | cmd, nu)."""
    O = obs_matrix(rho)
    return np.array([noise.realized_probs(cmd, nu) @ O[:, obs_real]
                     for nu in nu_grid])


class JointBelief:
    """b(theta, nu), stored as a |types| x |nu_grid| table."""

    def __init__(self, types: dict, nu_grid, noise: SlipNoise, rho: float, size: int):
        self.names = list(types)
        self.types = types
        self.nu_grid = np.asarray(nu_grid, dtype=float)
        self.noise, self.rho, self.size = noise, rho, size
        self.b = np.full((len(self.names), len(self.nu_grid)), 1.0)
        self.b /= self.b.sum()

    def update(self, state, cmd, next_state, obs_real):
        lt = np.array([teammate_likelihood(self.types[n], state, next_state.mate,
                                           self.size) for n in self.names])
        ln = robot_obs_likelihoods(self.noise, self.nu_grid, cmd, obs_real, self.rho)
        self.b *= np.outer(lt, ln)
        self.b /= self.b.sum()

    def type_posterior(self):
        return dict(zip(self.names, self.b.sum(axis=1)))

    def nu_posterior(self):
        return self.b.sum(axis=0)

    def nu_mean(self):
        return float(self.nu_posterior() @ self.nu_grid)


class TypeOnlyBelief:
    """Baseline: infers theta only; implicitly assumes nu = 0 (never uses
    the robot's own motion evidence)."""

    def __init__(self, types: dict, size: int):
        self.names, self.types, self.size = list(types), types, size
        self.b = np.full(len(self.names), 1.0 / len(self.names))

    def update(self, state, cmd, next_state, obs_real):
        lt = np.array([teammate_likelihood(self.types[n], state, next_state.mate,
                                           self.size) for n in self.names])
        self.b *= lt
        self.b /= self.b.sum()

    def type_posterior(self):
        return dict(zip(self.names, self.b))
