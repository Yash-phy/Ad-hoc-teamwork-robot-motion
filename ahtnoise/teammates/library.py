"""Teammate type library. Each type theta defines pi_theta(a | state).

Teammates are non-reactive (they ignore the robot) and have no execution
noise of their own; both are deliberate simplifications for the first study.
A small epsilon keeps every action's probability > 0 so Bayesian likelihoods
never hit exactly zero.
"""
import numpy as np

from ..env.noise import N_ACTIONS, STAY
from ..env.gridworld import greedy_step, manhattan


class Teammate:
    name = "base"
    reactive = False  # True if the policy depends on the robot's position

    def __init__(self, eps: float = 0.05):
        if not 0.0 <= eps < 1.0:
            raise ValueError("eps must be in [0, 1)")
        self.eps = eps

    def target(self, state):
        """Position of the item this type is heading for, or None."""
        raise NotImplementedError

    def action_probs(self, state) -> np.ndarray:
        tgt = self.target(state)
        greedy = STAY if tgt is None else greedy_step(state.mate, tgt)
        p = np.full(N_ACTIONS, self.eps / N_ACTIONS)
        p[greedy] += 1.0 - self.eps
        return p

    def act(self, state, rng: np.random.Generator) -> int:
        return int(rng.choice(N_ACTIONS, p=self.action_probs(state)))


class Nearest(Teammate):
    name = "nearest"

    def target(self, state):
        rem = state.remaining
        if not rem:
            return None
        # ties -> lowest item id (min is stable over id-ordered list)
        return min(rem, key=lambda ip: manhattan(state.mate, ip[1]))[1]


class Farthest(Teammate):
    name = "farthest"

    def target(self, state):
        rem = state.remaining
        if not rem:
            return None
        best = max(manhattan(state.mate, p) for _, p in rem)
        return next(p for _, p in rem if manhattan(state.mate, p) == best)


class FixedOrder(Teammate):
    name = "fixed_order"

    def target(self, state):
        rem = state.remaining
        return rem[0][1] if rem else None


class RandomWalk(Teammate):
    name = "random"

    def target(self, state):
        return None

    def action_probs(self, state) -> np.ndarray:
        return np.full(N_ACTIONS, 1.0 / N_ACTIONS)


def make_library(eps: float = 0.05):
    """Returns {name: teammate instance} for the default type set Theta."""
    return {t.name: t for t in (Nearest(eps), Farthest(eps),
                                FixedOrder(eps), RandomWalk(eps))}


class Yielding(Teammate):
    """Reactive: leaves items the robot is strictly closer to; takes the
    nearest of the rest (falls back to nearest overall)."""
    name = "yielding"
    reactive = True

    def target(self, state):
        rem = state.remaining
        if not rem:
            return None
        mine = [(i, p) for i, p in rem
                if manhattan(state.mate, p) <= manhattan(state.robot, p)]
        pool = mine or rem
        return min(pool, key=lambda ip: manhattan(state.mate, ip[1]))[1]


class Follower(Teammate):
    """Reactive: shadows the robot (stays put when already on it)."""
    name = "follower"
    reactive = True

    def target(self, state):
        return None if state.mate == state.robot else state.robot


def make_reactive_library(eps: float = 0.05):
    """Type set used for the main study (one non-reactive, two reactive)."""
    return {t.name: t for t in (Nearest(eps), Yielding(eps),
                                Follower(eps), RandomWalk(eps))}


class Splitter(Teammate):
    """Reactive: heads for the item FARTHEST from the robot (splits the work)."""
    name = "splitter"
    reactive = True

    def target(self, state):
        rem = state.remaining
        if not rem:
            return None
        best = max(manhattan(state.robot, p) for _, p in rem)
        return next(p for _, p in rem if manhattan(state.robot, p) == best)


def make_study_library(eps: float = 0.05):
    """Type set for the Step-4 study: yielding was dropped because it is
    nearly indistinguishable from nearest (see docs/findings_step3.md)."""
    return {t.name: t for t in (Nearest(eps), Follower(eps), Splitter(eps),
                                RandomWalk(eps))}


def make_all_library(eps: float = 0.05):
    """Every type we can simulate (environment side; includes unseen types)."""
    return {t.name: t for t in (Nearest(eps), Farthest(eps), FixedOrder(eps),
                                RandomWalk(eps), Yielding(eps), Follower(eps),
                                Splitter(eps))}
