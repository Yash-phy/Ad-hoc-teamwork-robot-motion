import numpy as np
import pytest

from ahtnoise.env import (GridWorld, SlipNoise, State, move, greedy_step,
                          STAY, UP, DOWN, LEFT, RIGHT, N_ACTIONS)
from ahtnoise.teammates import make_library, RandomWalk


@pytest.mark.parametrize("mode", ["stay", "random"])
@pytest.mark.parametrize("cmd", range(N_ACTIONS))
@pytest.mark.parametrize("nu", [0.0, 0.2, 1.0])
def test_noise_probs_are_distribution(mode, cmd, nu):
    p = SlipNoise(mode).realized_probs(cmd, nu)
    assert p.shape == (N_ACTIONS,)
    assert np.all(p >= 0) and np.isclose(p.sum(), 1.0)


def test_zero_noise_is_deterministic():
    p = SlipNoise("random").realized_probs(RIGHT, 0.0)
    assert p[RIGHT] == 1.0


def test_stay_mode_slip_mass_on_stay():
    p = SlipNoise("stay").realized_probs(UP, 0.3)
    assert np.isclose(p[UP], 0.7) and np.isclose(p[STAY], 0.3)


def test_invalid_noise_args():
    with pytest.raises(ValueError):
        SlipNoise("bogus")
    with pytest.raises(ValueError):
        SlipNoise().realized_probs(UP, 1.5)


def test_move_stays_in_bounds():
    assert move((0, 0), UP, 5) == (0, 0)
    assert move((0, 0), LEFT, 5) == (0, 0)
    assert move((4, 4), DOWN, 5) == (4, 4)
    assert move((4, 4), RIGHT, 5) == (4, 4)
    assert move((2, 2), DOWN, 5) == (3, 2)


def test_greedy_step():
    assert greedy_step((2, 2), (2, 2)) == STAY
    assert greedy_step((2, 2), (0, 2)) == UP
    assert greedy_step((2, 2), (2, 4)) == RIGHT
    assert greedy_step((2, 2), (4, 3)) == DOWN      # larger gap first
    assert greedy_step((2, 2), (3, 3)) == DOWN      # tie -> vertical


def test_reset_places_distinct_cells():
    env = GridWorld(size=5, n_items=4, teammate=RandomWalk(), seed=1)
    s = env.reset()
    cells = [s.robot, s.mate, *s.items]
    assert len(set(cells)) == len(cells)


def test_item_collection_and_done():
    env = GridWorld(size=5, n_items=1, max_steps=10, nu=0.0,
                    teammate=RandomWalk(), seed=0)
    env.reset()
    env.state = State(robot=(2, 2), mate=(0, 0), items=((2, 3),), t=0)
    # Force teammate not to interfere: patch its action to STAY
    env.teammate.act = lambda s, rng: STAY
    s, r, done, info = env.step(RIGHT)
    assert r == 1 and done and s.items == (None,)
    assert info["robot_realized"] == RIGHT and not info["slipped"]


def test_timeout_ends_episode():
    env = GridWorld(size=5, n_items=1, max_steps=3, teammate=RandomWalk(), seed=0)
    env.reset()
    env.state = State(robot=(0, 0), mate=(0, 1), items=((4, 4),), t=0)
    env.teammate.act = lambda s, rng: STAY
    done = False
    for _ in range(3):
        _, _, done, _ = env.step(STAY)
    assert done


def test_slip_frequency_matches_nu():
    nu = 0.3
    env = GridWorld(size=7, n_items=4, nu=nu, noise=SlipNoise("stay"),
                    teammate=RandomWalk(), seed=123, max_steps=10**9)
    env.reset()
    slips, n = 0, 4000
    for _ in range(n):
        env.state = State(robot=(3, 3), mate=(0, 0), items=((6, 6),) * 1 + (None,) * 3, t=0)
        _, _, _, info = env.step(RIGHT)
        slips += info["slipped"]
    assert abs(slips / n - nu) < 0.03


def test_seed_reproducible():
    lib = make_library()
    traj = []
    for _ in range(2):
        env = GridWorld(teammate=lib["nearest"], nu=0.2, seed=7)
        s = env.reset()
        out = [s]
        for _ in range(10):
            s, *_ = env.step(RIGHT)
            out.append(s)
        traj.append(out)
    assert traj[0] == traj[1]


def test_maximum_random_noise_is_command_independent():
    """At nu=1, random noise makes every executed action equally likely."""
    noise = SlipNoise("random")
    expected = np.full(N_ACTIONS, 1.0 / N_ACTIONS)
    for cmd in range(N_ACTIONS):
        assert np.allclose(noise.realized_probs(cmd, 1.0), expected)
