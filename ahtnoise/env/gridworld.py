"""Small cooperative grid world: a robot and a teammate collect items.

Ground-truth fields (info dict, teammate type, nu) are for evaluation only;
agents must not read them.
"""
from dataclasses import dataclass
from typing import Optional, Tuple

import numpy as np

from .noise import SlipNoise, N_ACTIONS, STAY, UP, DOWN, LEFT, RIGHT, DELTAS

Pos = Tuple[int, int]


@dataclass(frozen=True)
class State:
    robot: Pos
    mate: Pos
    items: Tuple[Optional[Pos], ...]  # None once collected; index = item id
    t: int = 0

    @property
    def remaining(self):
        """List of (item_id, position) for uncollected items."""
        return [(i, p) for i, p in enumerate(self.items) if p is not None]


def manhattan(a: Pos, b: Pos) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def move(pos: Pos, action: int, size: int) -> Pos:
    """Apply an action; moves that leave the grid keep the agent in place."""
    dr, dc = DELTAS[action]
    r, c = pos[0] + int(dr), pos[1] + int(dc)
    if 0 <= r < size and 0 <= c < size:
        return (r, c)
    return pos


def greedy_step(src: Pos, dst: Pos) -> int:
    """Deterministic step toward dst: reduce the larger axis gap first
    (ties -> vertical)."""
    dr, dc = dst[0] - src[0], dst[1] - src[1]
    if dr == 0 and dc == 0:
        return STAY
    if abs(dr) >= abs(dc):
        return UP if dr < 0 else DOWN
    return LEFT if dc < 0 else RIGHT


class GridWorld:
    def __init__(self, size=7, n_items=4, max_steps=30, nu=0.0,
                 noise: Optional[SlipNoise] = None, teammate=None, seed=None):
        if n_items + 2 > size * size:
            raise ValueError("grid too small for agents and items")
        self.size, self.n_items, self.max_steps = size, n_items, max_steps
        self.nu = nu
        self.noise = noise or SlipNoise("random")
        self.teammate = teammate
        self.rng = np.random.default_rng(seed)
        self.state: Optional[State] = None

    def reset(self) -> State:
        cells = self.rng.choice(self.size ** 2, self.n_items + 2, replace=False)
        pos = [(int(c) // self.size, int(c) % self.size) for c in cells]
        self.state = State(robot=pos[0], mate=pos[1], items=tuple(pos[2:]), t=0)
        return self.state

    def step(self, robot_cmd: int):
        s = self.state
        if s is None:
            raise RuntimeError("call reset() first")
        mate_a = self.teammate.act(s, self.rng)
        realized = self.noise.sample(robot_cmd, self.nu, self.rng)
        new_robot = move(s.robot, realized, self.size)
        new_mate = move(s.mate, mate_a, self.size)

        items, reward = list(s.items), 0
        for i, p in enumerate(items):
            if p is not None and (p == new_robot or p == new_mate):
                items[i] = None
                reward += 1
        t = s.t + 1
        done = all(p is None for p in items) or t >= self.max_steps
        self.state = State(new_robot, new_mate, tuple(items), t)
        info = {"robot_realized": realized, "mate_action": mate_a,
                "slipped": realized != robot_cmd}  # ground truth, eval only
        return self.state, reward, done, info
