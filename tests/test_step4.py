import numpy as np
import pytest

from ahtnoise.env import State, Observation, STAY
from ahtnoise.teammates import make_study_library, make_all_library
from ahtnoise.agents import JointAgent, PerceptionTrustingAgent, NoiseUnawareAgent
from ahtnoise.inference import PosJointBelief, ImpossibleObservationError
from ahtnoise.runner import run_episode, NU_GRID
from experiments.zoo import zoo


def test_splitter_targets_item_farthest_from_robot():
    lib = make_all_library()
    s = State(robot=(0, 0), mate=(3, 3), items=((0, 1), (6, 6), (3, 4)))
    assert lib["splitter"].target(s) == (6, 6)
    assert lib["nearest"].target(s) == (3, 4)          # differs -> distinguishable


def test_study_library_has_two_reactive_types():
    lib = make_study_library()
    assert sorted(n for n, t in lib.items() if t.reactive) == ["follower", "splitter"]


def test_item_mask_flag_changes_belief():
    lib = make_study_library()
    from ahtnoise.env import SlipNoise
    prev = Observation(mate=(0, 0), items=((5, 5), None, None, None), t=0)
    nxt = Observation(mate=(0, 1), items=(None, None, None, None), t=1, perceived_real=STAY)
    out = {}
    for flag in (True, False):
        f = PosJointBelief(lib, (0.3,), SlipNoise("random"), 0.5, 7, use_item_mask=flag)
        f.reset((3, 3)); f.b[:] = 1.0 / f.b.size
        f.update(STAY, prev, nxt)
        out[flag] = f.pos_marginal()[5 * 7 + 5]
    assert out[True] > 0.999 and out[False] < 0.5


def test_perception_trusting_follows_perceived_move():
    lib = make_study_library()
    a = PerceptionTrustingAgent(lib, 7)
    a.reset(Observation(mate=(0, 0), items=((6, 6),), t=0, robot_start=(3, 3)))
    o0 = Observation(mate=(0, 0), items=((6, 6),), t=0)
    o1 = Observation(mate=(0, 0), items=((6, 6),), t=1, perceived_real=4)  # RIGHT
    a.update(1, o0, o1)             # command was UP but perception says RIGHT
    assert a.pos == (3, 4)


def test_assumed_noise_mismatch_can_make_observation_impossible():
    """A misspecified motion model can assign zero likelihood to a real observation.

    This episode is intentionally expected to fail fast. The project does not
    add a recovery model; it reports the inconsistency rather than silently
    retaining a stale posterior.
    """
    with pytest.raises(ImpossibleObservationError, match="zero likelihood"):
        run_episode(zoo(["joint"])["joint"], "follower", 0.3, 0.2, seed=1,
                    env_noise_mode="stay", agent_noise_mode="random", agent_rho=0.0)


def test_unseen_type_is_representable():
    out = run_episode(zoo(["joint"])["joint"], "yielding", 0.2, 0.2, seed=1)
    assert out["map_type"] in make_study_library()
    out = run_episode(zoo(["oracle"])["oracle"], "yielding", 0.2, 0.2, seed=1)
    assert out["map_type"] == "yielding"


def test_ptrue_trajectory_has_one_entry_per_step():
    out = run_episode(zoo(["joint"])["joint"], "follower", 0.2, 0.2, seed=2)
    traj = [float(x) for x in out["ptrue_traj"].split(";")]
    assert len(traj) == out["steps"] and all(0.0 <= x <= 1.0 for x in traj)
    out = run_episode(zoo(["oracle"])["oracle"], "follower", 0.2, 0.2, seed=2)
    assert set(out["ptrue_traj"].split(";")) == {"1.0000"}
