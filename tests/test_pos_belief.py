import numpy as np
import pytest

from ahtnoise.env import (GridWorld, SlipNoise, Observer, Observation, State,
                          STAY, UP, RIGHT, N_ACTIONS)
from ahtnoise.inference import PosJointBelief, ImpossibleObservationError
from ahtnoise.teammates import make_reactive_library
from ahtnoise.runner import run_episode, NU_GRID
from ahtnoise.agents import OracleAgent, JointAgent, NoiseUnawareAgent, plan


def make_filter(nu_grid=NU_GRID, rho=0.2, size=7):
    return PosJointBelief(make_reactive_library(), nu_grid, SlipNoise("random"), rho, size)


def test_filter_normalised_and_localised_without_noise():
    """nu = rho = 0: the filter must track the true position exactly."""
    lib = make_reactive_library()
    noise = SlipNoise("random")
    env = GridWorld(nu=0.0, noise=noise, teammate=lib["nearest"], seed=3)
    ob = Observer(0.0, seed=1)
    f = make_filter(nu_grid=(0.0,), rho=0.0)
    s = env.reset(); o = ob.initial(s); f.reset(o.robot_start)
    rng = np.random.default_rng(0)
    for _ in range(12):
        cmd = int(rng.integers(N_ACTIONS))
        s, _, done, info = env.step(cmd)
        o2 = ob.observe(s, info["robot_realized"])
        f.update(cmd, o, o2); o = o2
        assert np.isclose(f.b.sum(), 1.0)
        assert f.map_pos() == s.robot
        if done: break


def test_item_pickup_localises_robot():
    f = make_filter(nu_grid=(0.3,), rho=0.5)
    f.reset((3, 3))
    # spread belief by hand, then observe the robot (not the mate) taking an item
    f.b[:] = 1.0 / f.b.size
    prev = Observation(mate=(0, 0), items=((5, 5), None, None, None), t=0)
    nxt = Observation(mate=(0, 1), items=(None, None, None, None), t=1, perceived_real=STAY)
    f.update(STAY, prev, nxt)
    assert f.map_pos() == (5, 5) and f.pos_marginal()[5 * 7 + 5] > 0.999


def test_reactive_types_entangle_position_and_type():
    """The fix: with reactive teammates the joint belief no longer factorises
    and noise-unaware type inference differs from joint inference."""
    lib = make_reactive_library()
    noise = SlipNoise("random")
    gaps, diffs = [], []
    for seed in range(15):
        env = GridWorld(nu=0.3, noise=noise, teammate=lib["follower"], seed=seed)
        ob = Observer(0.2, seed=seed + 1)
        j = JointAgent(lib, NU_GRID, noise, 0.2, 7)
        u = NoiseUnawareAgent(lib, 7)
        s = env.reset(); o = ob.initial(s); j.reset(o); u.reset(o)
        done = False
        while not done:
            cmd = j.act(o)
            s, _, done, info = env.step(cmd)
            o2 = ob.observe(s, info["robot_realized"])
            j.update(cmd, o, o2); u.update(cmd, o, o2); o = o2
            # dependence between position and type in the joint belief, AT EVERY
            # STEP (an item pick-up can collapse position uncertainty to a point)
            pt = j.f.b.sum(axis=2)
            gaps.append(np.abs(pt - np.outer(pt.sum(1), pt.sum(0))).max())
            pj, pu = j.f.type_posterior(), u.type_posterior()
            diffs.append(max(abs(pj[k] - pu[k]) for k in pj))
    assert max(gaps) > 1e-3
    assert max(diffs) > 0.05


def test_oracle_does_not_get_ground_truth_leak_for_others():
    lib = make_reactive_library()
    assert OracleAgent.needs_truth and not JointAgent.needs_truth
    assert not NoiseUnawareAgent.needs_truth


def test_plan_avoids_item_teammate_will_take():
    lib = make_reactive_library()
    # teammate is adjacent to (2,3); robot is farther -> robot should pick the other item
    obs = Observation(mate=(2, 2), items=((2, 3), (6, 0)), t=0)
    post = {"nearest": 1.0, "yielding": 0.0, "follower": 0.0, "random": 0.0}
    cmd = plan((2, 5), obs, post, lib)
    # heading to (6,0) means moving DOWN or LEFT, not LEFT toward (2,3) only
    from ahtnoise.env import greedy_step
    assert cmd == greedy_step((2, 5), (6, 0))


def test_run_episode_smoke():
    out = run_episode(lambda c: JointAgent(c.lib, NU_GRID, c.noise, c.rho, c.size),
                      "follower", 0.2, 0.2, seed=0)
    assert 1 <= out["steps"] <= 30 and 0 <= out["type_correct"] <= 1


class _UniformTeammate:
    """Non-reactive teammate with a known, position-independent policy."""
    reactive = False

    def action_probs(self, state):
        return np.full(N_ACTIONS, 1.0 / N_ACTIONS)


def test_joint_update_matches_independent_enumeration():
    """Compare the filter against an explicit sum over prior states and actions.

    This tiny 2x2 case independently enumerates:
      prior(x, nu) * P(executed action | command, nu)
                    * P(perceived action | executed action)
                    * P(next position | current position, executed action)
    The teammate likelihood is constant across robot states and therefore
    cancels during normalisation.
    """
    from ahtnoise.env import move, obs_matrix

    size = 2
    nu_grid = (0.0, 0.5)
    rho = 0.2
    noise = SlipNoise("random")
    teammate = _UniformTeammate()
    f = PosJointBelief({"uniform": teammate}, nu_grid, noise, rho, size)

    prior = np.array([
        [[0.05, 0.10]],
        [[0.15, 0.20]],
        [[0.10, 0.15]],
        [[0.10, 0.15]],
    ], dtype=float)
    prior /= prior.sum()
    f.b = prior.copy()

    obs_prev = Observation(mate=(0, 0), items=(None,), t=0)
    obs_next = Observation(mate=(0, 0), items=(None,), t=1, perceived_real=RIGHT)
    cmd = 1  # UP

    expected = np.zeros_like(prior)
    O = obs_matrix(rho)
    for old_idx in range(size * size):
        old_pos = (old_idx // size, old_idx % size)
        for nu_idx, nu in enumerate(nu_grid):
            for executed in range(N_ACTIONS):
                new_pos = move(old_pos, executed, size)
                new_idx = new_pos[0] * size + new_pos[1]
                likelihood = (
                    noise.realized_probs(cmd, nu)[executed]
                    * O[executed, RIGHT]
                )
                expected[new_idx, 0, nu_idx] += (
                    prior[old_idx, 0, nu_idx] * likelihood
                )

    expected /= expected.sum()
    f.update(cmd, obs_prev, obs_next)

    assert np.allclose(f.b, expected, rtol=1e-12, atol=1e-12)



def test_impossible_observation_raises_without_changing_prior():
    """An item-localisation constraint outside the reachable set is impossible."""
    size = 2
    teammate = _UniformTeammate()
    f = PosJointBelief(
        {"uniform": teammate}, (0.0,), SlipNoise("random"), 0.2, size
    )
    f.reset((0, 0))
    prior = f.b.copy()

    # The item at (1, 1) disappears, implying the robot collected it.
    # From (0, 0), that cell cannot be reached in a single grid move.
    obs_prev = Observation(mate=(0, 0), items=((1, 1),), t=0)
    obs_next = Observation(
        mate=(0, 0), items=(None,), t=1, perceived_real=STAY
    )

    with pytest.raises(ImpossibleObservationError, match="zero likelihood"):
        f.update(STAY, obs_prev, obs_next)

    # The failed update must not silently replace or corrupt the prior.
    assert np.array_equal(f.b, prior)


def test_corner_wall_bump_preserves_position_and_updates_noise_belief():
    """A perceived move into a wall leaves position fixed but informs nu."""
    size = 2
    teammate = _UniformTeammate()
    f = PosJointBelief(
        {"uniform": teammate}, (0.0, 1.0), SlipNoise("random"), 0.0, size
    )

    # The robot is known to be at the upper-left corner. Prior mass over nu
    # is 0.25 at zero noise and 0.75 at maximum noise.
    f.b = np.zeros((size * size, 1, 2))
    f.b[0, 0, :] = (0.25, 0.75)

    obs_prev = Observation(mate=(1, 1), items=(None,), t=0)
    obs_next = Observation(
        mate=(1, 1), items=(None,), t=1, perceived_real=UP
    )
    f.update(UP, obs_prev, obs_next)

    # UP is executed with probability 1 at nu=0 and 1/5 at nu=1.
    # At (0, 0), executing UP bumps into the boundary, so position is unchanged.
    assert np.allclose(f.pos_marginal(), [1.0, 0.0, 0.0, 0.0])
    assert np.allclose(f.nu_posterior(), [5.0 / 8.0, 3.0 / 8.0])
    assert np.isclose(f.b.sum(), 1.0)



def test_maximum_noise_filter_uses_observed_executed_action_not_command():
    """At nu=1, random execution noise removes dependence on the command.

    With exact action perception (rho=0), observing UP identifies the executed
    action even when the commanded action was RIGHT.
    """
    size = 3
    teammate = _UniformTeammate()
    f = PosJointBelief(
        {"uniform": teammate}, (1.0,), SlipNoise("random"), 0.0, size
    )
    f.reset((1, 1))

    obs_prev = Observation(mate=(2, 2), items=(None,), t=0)
    obs_next = Observation(
        mate=(2, 2), items=(None,), t=1, perceived_real=UP
    )
    f.update(RIGHT, obs_prev, obs_next)

    expected = np.zeros(size * size)
    expected[0 * size + 1] = 1.0  # UP from the centre cell (1, 1).
    assert np.allclose(f.pos_marginal(), expected)
    assert np.allclose(f.nu_posterior(), [1.0])
    assert np.isclose(f.b.sum(), 1.0)



def test_repeated_uninformative_observations_preserve_joint_belief():
    """Evidence independent of the hidden state must not change its posterior.

    With STAY noise, commanding STAY always executes STAY for every nu.
    With rho=1, the perceived action is uniformly random and carries no
    information about the executed action. A uniform teammate staying at an
    interior cell also contributes the same likelihood for every robot state.
    """
    size = 3
    teammate = _UniformTeammate()
    f = PosJointBelief(
        {"uniform": teammate}, (0.0, 0.4, 1.0),
        SlipNoise("stay"), 1.0, size
    )
    f.reset((1, 1))

    # Give the noise parameter a non-degenerate prior so the test can detect
    # any unintended posterior drift.
    f.b[4, 0, :] = (0.2, 0.3, 0.5)
    prior = f.b.copy()

    obs = Observation(mate=(1, 1), items=(None,), t=0)
    for step in range(5):
        obs_next = Observation(
            mate=(1, 1), items=(None,), t=step + 1, perceived_real=STAY
        )
        f.update(STAY, obs, obs_next)
        assert np.allclose(f.b, prior, rtol=1e-12, atol=1e-12)
        assert np.isclose(f.b.sum(), 1.0)
        obs = obs_next



def test_exact_perception_updates_noise_posterior_from_observed_action():
    """With rho=0, observing an action identifies the executed action exactly."""
    size = 3
    teammate = _UniformTeammate()
    nu_grid = (0.0, 0.5, 1.0)
    f = PosJointBelief(
        {"uniform": teammate}, nu_grid, SlipNoise("random"), 0.0, size
    )
    f.reset((1, 1))
    f.b[4, 0, :] = (1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0)
    f.b /= f.b.sum()

    obs_prev = Observation(mate=(2, 2), items=(None,), t=0)
    obs_next = Observation(
        mate=(2, 2), items=(None,), t=1, perceived_real=STAY
    )
    f.update(RIGHT, obs_prev, obs_next)

    # Under random execution noise, P(STAY | command=RIGHT, nu) = nu / 5.
    # The exact observation therefore eliminates nu=0 and reweights the rest.
    assert np.allclose(f.nu_posterior(), [0.0, 1.0 / 3.0, 2.0 / 3.0])
    expected_position = np.zeros(size * size)
    expected_position[4] = 1.0
    assert np.allclose(f.pos_marginal(), expected_position)
    assert np.isclose(f.b.sum(), 1.0)


def test_maximum_perception_noise_leaves_noise_posterior_unchanged():
    """With rho=1, perceived action is independent of executed action and nu."""
    size = 3
    teammate = _UniformTeammate()
    nu_grid = (0.0, 0.5, 1.0)
    f = PosJointBelief(
        {"uniform": teammate}, nu_grid, SlipNoise("random"), 1.0, size
    )
    f.reset((1, 1))
    prior_nu = np.array([0.2, 0.3, 0.5])
    f.b[4, 0, :] = prior_nu
    prior_nu = f.nu_posterior().copy()

    obs_prev = Observation(mate=(2, 2), items=(None,), t=0)
    obs_next = Observation(
        mate=(2, 2), items=(None,), t=1, perceived_real=STAY
    )
    f.update(RIGHT, obs_prev, obs_next)

    assert np.allclose(f.nu_posterior(), prior_nu)
    assert np.isclose(f.b.sum(), 1.0)
