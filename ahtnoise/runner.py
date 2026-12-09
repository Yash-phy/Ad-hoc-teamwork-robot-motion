"""Episode runner: enforces the partial-observation interface and lets the
agent's ASSUMPTIONS (noise model, rho, teammate library) differ from the truth."""
from dataclasses import dataclass

import numpy as np

from .env import GridWorld, SlipNoise, Observer
from .teammates import make_reactive_library, make_study_library, make_all_library

NU_GRID = (0.0, 0.1, 0.2, 0.3, 0.4)
SIZE, N_ITEMS, MAX_STEPS = 7, 4, 30
LIBS = {"reactive": make_reactive_library, "study": make_study_library}


@dataclass
class Ctx:
    """Everything an agent factory may use. lib/noise/rho are what the agent
    ASSUMES; env_lib (all simulatable types) is only for the oracle."""
    lib: dict
    env_lib: dict
    noise: SlipNoise
    rho: float
    size: int
    mate: str


def run_episode(agent_factory, mate_name, nu, rho, seed, size=SIZE, n_items=N_ITEMS,
                max_steps=MAX_STEPS, library="study", env_noise_mode="random",
                agent_noise_mode=None, agent_rho=None):
    env_lib = make_all_library()
    agent_lib = LIBS[library]()
    env = GridWorld(size=size, n_items=n_items, max_steps=max_steps, nu=nu,
                    noise=SlipNoise(env_noise_mode), teammate=env_lib[mate_name], seed=seed)
    observer = Observer(rho, seed=seed + 10_000)
    ctx = Ctx(agent_lib, env_lib, SlipNoise(agent_noise_mode or env_noise_mode),
              rho if agent_rho is None else agent_rho, size, mate_name)
    agent = agent_factory(ctx)

    state = env.reset()
    obs = observer.initial(state)
    agent.reset(obs)
    done, pos_errs, ptrue = False, [], []
    while not done:
        cmd = agent.act(obs, true_state=state if agent.needs_truth else None)
        state, _, done, info = env.step(cmd)
        obs_next = observer.observe(state, info["robot_realized"])
        agent.update(cmd, obs, obs_next)
        obs = obs_next
        d = agent.diagnostics(state, mate_name)
        pos_errs.append(d["pos_err"])
        ptrue.append(d["p_true"])
    return {"steps": state.t, "type_correct": d["type_correct"], "map_type": d["map_type"],
            "pos_err": float(np.mean(pos_errs)), "nu_mean": d["nu_mean"],
            "ptrue_traj": ";".join(f"{x:.4f}" for x in ptrue)}
