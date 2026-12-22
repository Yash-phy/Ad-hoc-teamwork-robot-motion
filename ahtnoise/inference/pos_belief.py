"""Exact Bayes filter over (robot position, teammate type, noise level nu).

The robot knows its start cell, then only sees (a) the teammate, (b) the
items, (c) a noisy perception of the move it executed. Reactive teammates
respond to the robot's TRUE position, so a mis-tracked position makes the
teammate look like a different type: this is the ambiguity under study.
"""
import numpy as np

from ..env.noise import SlipNoise, obs_matrix, N_ACTIONS
from ..env.gridworld import move, State
from .belief import teammate_likelihood


class ImpossibleObservationError(RuntimeError):
    """Raised when an observation has zero probability under the current model."""


class PosJointBelief:
    def __init__(self, types: dict, nu_grid, noise: SlipNoise, rho: float, size: int,
                 use_item_mask: bool = True):
        self.use_item_mask = use_item_mask
        self.names, self.types = list(types), types
        self.nu_grid = np.asarray(nu_grid, dtype=float)
        self.noise, self.rho, self.size = noise, rho, size
        self.P = size * size
        self.O = obs_matrix(rho)
        # T[a][idx] = destination cell index when action a is executed from idx
        self.T = np.array([[self._idx(move((i // size, i % size), a, size))
                            for i in range(self.P)] for a in range(N_ACTIONS)])
        self.b = None

    def _idx(self, pos):
        return pos[0] * self.size + pos[1]

    def reset(self, robot_start):
        self.b = np.zeros((self.P, len(self.names), len(self.nu_grid)))
        self.b[self._idx(robot_start)] = 1.0
        self.b /= self.b.sum()

    # --- likelihood of the teammate's observed move, per hypothesised robot cell
    def _mate_lik(self, obs_prev, obs_next):
        L = np.empty((self.P, len(self.names)))
        for k, n in enumerate(self.names):
            tm = self.types[n]
            if not tm.reactive:
                st = State((0, 0), obs_prev.mate, obs_prev.items, obs_prev.t)
                L[:, k] = teammate_likelihood(tm, st, obs_next.mate, self.size)
            else:
                for i in range(self.P):
                    st = State((i // self.size, i % self.size), obs_prev.mate,
                               obs_prev.items, obs_prev.t)
                    L[i, k] = teammate_likelihood(tm, st, obs_next.mate, self.size)
        return L

    # --- item pick-ups localise the robot (it must stand on what it collected)
    def _item_mask(self, obs_prev, obs_next):
        mask = np.ones(self.P)
        for p0, p1 in zip(obs_prev.items, obs_next.items):
            if p0 is None:
                continue
            idx = self._idx(p0)
            if p1 is None:
                if p0 != obs_next.mate:      # teammate didn't take it => robot did
                    only = np.zeros(self.P)
                    only[idx] = 1.0
                    mask *= only
            else:
                mask[idx] = 0.0              # still there => robot is not on it
        return mask

    def update(self, cmd, obs_prev, obs_next):
        L = self._mate_lik(obs_prev, obs_next)                 # (P, Theta)
        base = self.b * L[:, :, None]                          # before robot moves
        new = np.zeros_like(self.b)
        for a in range(N_ACTIONS):
            # w[nu] = P(executed a | cmd, nu) * P(perceived obs | executed a)
            w = np.array([self.noise.realized_probs(cmd, nu)[a] for nu in self.nu_grid]) \
                * self.O[a, obs_next.perceived_real]
            np.add.at(new, self.T[a], base * w[None, None, :])
        if self.use_item_mask:
            new *= self._item_mask(obs_prev, obs_next)[:, None, None]
        total = new.sum()
        if not np.isfinite(total):
            raise FloatingPointError(
                "Non-finite posterior normaliser in PosJointBelief.update."
            )
        if total <= 0:
            raise ImpossibleObservationError(
                "The observation has zero likelihood under the current belief "
                "and model; the posterior was not updated. Check for model "
                "mismatch, inconsistent observations, or numerical underflow."
            )
        self.b = new / total

    # --- marginals
    def pos_marginal(self):
        return self.b.sum(axis=(1, 2))

    def map_pos(self):
        i = int(self.pos_marginal().argmax())
        return (i // self.size, i % self.size)

    def type_posterior(self):
        return dict(zip(self.names, self.b.sum(axis=(0, 2))))

    def nu_posterior(self):
        return self.b.sum(axis=(0, 1))

    def nu_mean(self):
        return float(self.nu_posterior() @ self.nu_grid)
