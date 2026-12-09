"""Agent factories. Each takes a runner.Ctx."""
from ahtnoise.agents import (OracleAgent, JointAgent, NoiseUnawareAgent,
                             PerceptionTrustingAgent)
from ahtnoise.runner import NU_GRID

FIXED_NU = 0.2


def zoo(names):
    all_ = {
        "oracle":       lambda c: OracleAgent(c.env_lib, c.mate, c.size),
        "joint":        lambda c: JointAgent(c.lib, NU_GRID, c.noise, c.rho, c.size),
        "joint_nomask": lambda c: JointAgent(c.lib, NU_GRID, c.noise, c.rho, c.size,
                                             name="joint_nomask", use_item_mask=False),
        "fixed_noise":  lambda c: JointAgent(c.lib, (FIXED_NU,), c.noise, c.rho, c.size,
                                             name="fixed_noise"),
        "type_only":    lambda c: NoiseUnawareAgent(c.lib, c.size),
        "percep_trust": lambda c: PerceptionTrustingAgent(c.lib, c.size),
    }
    return {n: all_[n] for n in names}
