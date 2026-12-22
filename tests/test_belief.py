import numpy as np

from ahtnoise.env import GridWorld, SlipNoise, greedy_step, manhattan, STAY
from ahtnoise.env.noise import observe_realized, obs_matrix
from ahtnoise.inference import JointBelief, TypeOnlyBelief
from ahtnoise.teammates import make_library

NU_GRID = [0.0, 0.1, 0.2, 0.3, 0.4]


def robot_nearest(s):
    rem = s.remaining
    if not rem:
        return STAY
    return greedy_step(s.robot, min(rem, key=lambda ip: manhattan(s.robot, ip[1]))[1])


def rollout(mate, nu, rho, steps, seed, belief_cls="joint"):
    lib = make_library()
    noise = SlipNoise("random")
    env = GridWorld(nu=nu, noise=noise, teammate=lib[mate], seed=seed, max_steps=steps)
    rng = np.random.default_rng(seed + 10_000)
    jb = JointBelief(lib, NU_GRID, noise, rho, env.size)
    tb = TypeOnlyBelief(lib, env.size)
    s, done = env.reset(), False
    while not done:
        cmd = robot_nearest(s)
        s2, _, done, info = env.step(cmd)
        obs = observe_realized(info["robot_realized"], rho, rng)
        jb.update(s, cmd, s2, obs)
        tb.update(s, cmd, s2, obs)
        s = s2
    return jb, tb


def test_obs_matrix_rows_sum_to_one():
    assert np.allclose(obs_matrix(0.3).sum(axis=1), 1.0)


def test_belief_is_distribution():
    jb, tb = rollout("nearest", 0.2, 0.2, 10, seed=0)
    assert np.isclose(jb.b.sum(), 1.0) and np.isclose(tb.b.sum(), 1.0)


def test_type_identified_for_clearly_different_types():
    hits = 0
    for seed in range(30):
        jb, _ = rollout("random", 0.2, 0.2, 12, seed)
        post = jb.type_posterior()
        hits += max(post, key=post.get) == "random"
    assert hits >= 27


def test_nu_posterior_mean_increases_with_true_nu():
    means = []
    for nu in (0.0, 0.4):
        m = np.mean([rollout("nearest", nu, 0.1, 30, s)[0].nu_mean()
                     for s in range(20)])
        means.append(m)
    assert means[1] > means[0] + 0.05


def test_joint_belief_factorizes_in_current_design():
    """Key finding: with a non-reactive teammate and exact teammate
    observations, b(theta, nu) = b(theta) b(nu) at every step."""
    for seed in range(10):
        jb, tb = rollout("farthest", 0.3, 0.2, 15, seed)
        prod = np.outer(jb.b.sum(axis=1), jb.b.sum(axis=0))
        assert np.max(np.abs(jb.b - prod)) < 1e-12
        # ... and therefore type-only inference gives the SAME type posterior
        for n in jb.names:
            assert abs(jb.type_posterior()[n] - tb.type_posterior()[n]) < 1e-12


def test_observation_matrix_perception_noise_extremes():
    """rho=0 is exact perception; rho=1 is independent uniform perception."""
    exact = obs_matrix(0.0)
    uninformative = obs_matrix(1.0)

    assert np.allclose(exact, np.eye(5))
    assert np.allclose(uninformative, np.full((5, 5), 1.0 / 5.0))
