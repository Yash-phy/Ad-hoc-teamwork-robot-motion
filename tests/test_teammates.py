import numpy as np
import pytest

from ahtnoise.env import State, N_ACTIONS, UP, DOWN, LEFT, RIGHT, STAY
from ahtnoise.teammates import make_library


@pytest.fixture
def lib():
    return make_library(eps=0.05)


def test_probs_valid_for_all_types(lib):
    s = State(robot=(0, 0), mate=(3, 3), items=((1, 1), (6, 6), None, (3, 5)))
    for t in lib.values():
        p = t.action_probs(s)
        assert p.shape == (N_ACTIONS,) and np.isclose(p.sum(), 1.0)
        assert np.all(p > 0)           # eps keeps likelihoods nonzero


def test_nearest_vs_farthest_pick_different_targets(lib):
    s = State(robot=(0, 0), mate=(3, 3), items=((3, 4), (0, 0)))
    assert lib["nearest"].target(s) == (3, 4)
    assert lib["farthest"].target(s) == (0, 0)


def test_fixed_order_uses_lowest_remaining_id(lib):
    s = State(robot=(0, 0), mate=(3, 3), items=(None, (6, 6), (3, 4)))
    assert lib["fixed_order"].target(s) == (6, 6)


def test_greedy_mass_goes_to_correct_action(lib):
    s = State(robot=(0, 0), mate=(3, 3), items=((0, 3),))
    p = lib["nearest"].action_probs(s)
    assert p.argmax() == UP and np.isclose(p[UP], 0.95 + 0.05 / 5)


def test_no_items_means_stay(lib):
    s = State(robot=(0, 0), mate=(3, 3), items=(None, None))
    for name in ("nearest", "farthest", "fixed_order"):
        assert lib[name].action_probs(s).argmax() == STAY


def test_random_is_uniform(lib):
    s = State(robot=(0, 0), mate=(3, 3), items=((1, 1),))
    assert np.allclose(lib["random"].action_probs(s), 0.2)


def test_act_empirical_matches_probs(lib):
    rng = np.random.default_rng(0)
    s = State(robot=(0, 0), mate=(3, 3), items=((3, 0),))
    t = lib["nearest"]
    acts = [t.act(s, rng) for _ in range(5000)]
    freq = np.bincount(acts, minlength=N_ACTIONS) / len(acts)
    assert np.allclose(freq, t.action_probs(s), atol=0.02)


def test_invalid_eps():
    with pytest.raises(ValueError):
        make_library(eps=1.0)
