"""Robot agents. All share one planner; they differ only in what they BELIEVE
about (own position, teammate type). Only OracleAgent may read ground truth.

Interface:  reset(obs0) ; act(obs, true_state=None) -> cmd ; update(cmd, obs, obs_next)
diagnostics(true_state, true_type) -> dict(type_correct, map_type, pos_err, nu_mean)
"""
import numpy as np

from ..env.noise import SlipNoise, STAY
from ..env.gridworld import State, greedy_step, manhattan, move
from ..inference.pos_belief import PosJointBelief
from ..inference.belief import teammate_likelihood

PENALTY = 10.0


def plan(robot_est, obs, type_post, types):
    """Go for the item minimising distance + penalty if the teammate is
    (probably) heading there and is at least as close."""
    rem = [(i, p) for i, p in enumerate(obs.items) if p is not None]
    if not rem:
        return STAY
    st = State(robot_est, obs.mate, obs.items, obs.t)
    tgts = {n: types[n].target(st) for n in types}
    best, best_cost = None, np.inf
    for _, p in rem:
        dr, dm = manhattan(robot_est, p), manhattan(obs.mate, p)
        pen = sum(w for n, w in type_post.items() if tgts[n] == p and dm <= dr)
        cost = dr + PENALTY * pen
        if cost < best_cost:
            best, best_cost = p, cost
    return greedy_step(robot_est, best)


class OracleAgent:
    """Upper bound: knows its true position and the true teammate type."""
    needs_truth = True

    def __init__(self, types, true_type, size):
        self.types, self.true_type, self.size = types, true_type, size
        self.name = "oracle"

    def reset(self, obs0): pass

    def act(self, obs, true_state=None):
        post = {n: float(n == self.true_type) for n in self.types}
        return plan(true_state.robot, obs, post, self.types)

    def update(self, cmd, obs, obs_next): pass

    def diagnostics(self, true_state, true_type):
        return {"type_correct": 1.0, "map_type": self.true_type, "pos_err": 0.0,
                "nu_mean": np.nan, "p_true": 1.0}


class JointAgent:
    """Infers (position, type, nu) jointly. With a single-value nu_grid it
    becomes the 'fixed-noise' baseline; use_item_mask=False drops the
    item-pickup localisation (ablation)."""
    needs_truth = False

    def __init__(self, types, nu_grid, noise: SlipNoise, rho, size, name="joint",
                 use_item_mask=True):
        self.types, self.name = types, name
        self.f = PosJointBelief(types, nu_grid, noise, rho, size, use_item_mask)

    def reset(self, obs0): self.f.reset(obs0.robot_start)

    def act(self, obs, true_state=None):
        return plan(self.f.map_pos(), obs, self.f.type_posterior(), self.types)

    def update(self, cmd, obs, obs_next): self.f.update(cmd, obs, obs_next)

    def diagnostics(self, true_state, true_type):
        post = self.f.type_posterior()
        m = max(post, key=post.get)
        return {"type_correct": float(m == true_type), "map_type": m,
                "pos_err": manhattan(self.f.map_pos(), true_state.robot),
                "nu_mean": self.f.nu_mean(), "p_true": float(post.get(true_type, 0.0))}


class _DeadReckoningAgent:
    """Infers the teammate type only; tracks own position by dead reckoning."""
    needs_truth = False

    def __init__(self, types, size):
        self.types, self.size = types, size
        self.names = list(types)

    def reset(self, obs0):
        self.pos = obs0.robot_start
        self.b = np.full(len(self.names), 1.0 / len(self.names))

    def type_posterior(self): return dict(zip(self.names, self.b))

    def act(self, obs, true_state=None):
        return plan(self.pos, obs, self.type_posterior(), self.types)

    def _dr_move(self, cmd, obs_next):
        raise NotImplementedError

    def update(self, cmd, obs, obs_next):
        st = State(self.pos, obs.mate, obs.items, obs.t)
        lt = np.array([teammate_likelihood(self.types[n], st, obs_next.mate, self.size)
                       for n in self.names])
        self.b = self.b * lt
        self.b /= self.b.sum()
        self.pos = move(self.pos, self._dr_move(cmd, obs_next), self.size)

    def diagnostics(self, true_state, true_type):
        post = self.type_posterior()
        m = max(post, key=post.get)
        return {"type_correct": float(m == true_type), "map_type": m,
                "pos_err": manhattan(self.pos, true_state.robot), "nu_mean": np.nan,
                "p_true": float(post.get(true_type, 0.0))}


class NoiseUnawareAgent(_DeadReckoningAgent):
    """Assumes its commands execute exactly (nu = 0)."""
    name = "type_only"

    def _dr_move(self, cmd, obs_next): return cmd


class PerceptionTrustingAgent(_DeadReckoningAgent):
    """Stronger baseline: dead-reckons from its PERCEIVED executed moves,
    treating that perception as exact. Never models nu or rho."""
    name = "percep_trust"

    def _dr_move(self, cmd, obs_next): return obs_next.perceived_real
