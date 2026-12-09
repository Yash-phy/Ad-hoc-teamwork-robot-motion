"""Robot execution-noise model.

The same class is used by the environment (to sample) and, later, by the
inference code (to compute likelihoods), so the two can never disagree.
"""
import numpy as np

ACTIONS = ("stay", "up", "down", "left", "right")
N_ACTIONS = 5
STAY, UP, DOWN, LEFT, RIGHT = range(5)
DELTAS = np.array([[0, 0], [-1, 0], [1, 0], [0, -1], [0, 1]])


class SlipNoise:
    """With probability nu the commanded action is corrupted.

    mode="stay":   a slip replaces the command with STAY.
    mode="random": a slip replaces the command with a uniformly random action
                   (which may coincide with the command, so the effective
                   deviation probability is nu * 4/5).
    """

    def __init__(self, mode: str = "random"):
        if mode not in ("stay", "random"):
            raise ValueError("mode must be 'stay' or 'random'")
        self.mode = mode

    def realized_probs(self, cmd: int, nu: float) -> np.ndarray:
        """P(realized action | commanded action, nu) as a length-5 vector."""
        if not 0.0 <= nu <= 1.0:
            raise ValueError("nu must be in [0, 1]")
        p = np.zeros(N_ACTIONS)
        p[cmd] += 1.0 - nu
        if self.mode == "stay":
            p[STAY] += nu
        else:
            p += nu / N_ACTIONS
        return p

    def sample(self, cmd: int, nu: float, rng: np.random.Generator) -> int:
        return int(rng.choice(N_ACTIONS, p=self.realized_probs(cmd, nu)))


def obs_matrix(rho: float) -> np.ndarray:
    """O[real, obs] = P(robot perceives `obs` | it actually executed `real`).

    With probability rho the perceived realized action is replaced by a
    uniformly random action (proprioceptive / odometry error).
    """
    if not 0.0 <= rho <= 1.0:
        raise ValueError("rho must be in [0, 1]")
    return (1.0 - rho) * np.eye(N_ACTIONS) + rho / N_ACTIONS


def observe_realized(real: int, rho: float, rng: np.random.Generator) -> int:
    return int(rng.choice(N_ACTIONS, p=obs_matrix(rho)[real]))
