"""What the robot actually sees (the true robot position is NOT included)."""
from dataclasses import dataclass
from typing import Optional, Tuple

import numpy as np

from .noise import observe_realized
from .gridworld import Pos, State


@dataclass(frozen=True)
class Observation:
    mate: Pos
    items: Tuple[Optional[Pos], ...]
    t: int
    robot_start: Optional[Pos] = None      # only given at t = 0
    perceived_real: Optional[int] = None   # noisy perception of own executed move


class Observer:
    def __init__(self, rho: float, seed=None):
        self.rho = rho
        self.rng = np.random.default_rng(seed)

    def initial(self, s: State) -> Observation:
        return Observation(s.mate, s.items, s.t, robot_start=s.robot)

    def observe(self, s: State, realized: int) -> Observation:
        return Observation(s.mate, s.items, s.t,
                           perceived_real=observe_realized(realized, self.rho, self.rng))
