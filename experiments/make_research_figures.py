"""Generate focused, presentation-ready figures from the recorded Step 4/5 data.

Run from the repository root:
    python -m experiments.make_research_figures

Outputs:
    docs/figures/fig_performance_vs_slip.png
    docs/figures/fig_follower_identification_vs_slip.png
    docs/figures/fig_follower_posterior_over_time.png

Intervals are descriptive normal-approximation 95% intervals (mean +/- 1.96
standard errors). They are not paired-bootstrap intervals.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIGURES = ROOT / "docs" / "figures"

AGENT_ORDER = [
    "oracle", "joint", "joint_nomask", "fixed_noise", "percep_trust", "type_only"
]
STYLES = {
    "oracle": {"color": "black", "linestyle": "--", "marker": "o"},
    "joint": {"color": "tab:blue", "linestyle": "-", "marker": "o"},
    "joint_nomask": {"color": "tab:purple", "linestyle": "-", "marker": "D"},
    "fixed_noise": {"color": "tab:green", "linestyle": ":", "marker": "s"},
    "percep_trust": {"color": "tab:orange", "linestyle": "-", "marker": "v"},
    "type_only": {"color": "tab:red", "linestyle": "-", "marker": "^"},
}
# The three strongest methods can overlap near posterior probability 1.
# Give them distinct line patterns and staggered markers without changing data.
POSTERIOR_STYLES = {
    "joint": {
        "color": "tab:blue", "linestyle": "-", "marker": "o",
        "markevery": (0, 7), "zorder": 5,
    },
    "joint_nomask": {
        "color": "tab:purple", "linestyle": "--", "marker": "D",
        "markevery": (2, 7), "zorder": 4,
    },
    "fixed_noise": {
        "color": "tab:green", "linestyle": "-.", "marker": "s",
        "markevery": (4, 7), "zorder": 3,
    },
    "percep_trust": {
        "color": "tab:orange", "linestyle": "-", "marker": "v",
        "markevery": (1, 7), "zorder": 2,
    },
    "type_only": {
        "color": "tab:red", "linestyle": ":", "marker": "^",
        "markevery": (3, 7), "zorder": 1,
    },
}


def load_csv(path: Path, required: set[str]) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"Required results file not found: {path.relative_to(ROOT)}. "
            "Run the corresponding experiment first."
        )
    frame = pd.read_csv(path)
    missing = sorted(required - set(frame.columns))
    if missing:
        raise ValueError(f"{path.name} is missing required columns: {missing}")
    return frame


def mean_ci(values: pd.Series) -> tuple[float, float, float]:
    values = pd.to_numeric(values, errors="coerce").dropna().to_numpy(dtype=float)
    if len(values) == 0:
        return np.nan, np.nan, np.nan
    mean = float(values.mean())
    if len(values) == 1:
        return mean, mean, mean
    half_width = 1.96 * float(values.std(ddof=1)) / np.sqrt(len(values))
    return mean, mean - half_width, mean + half_width


def plot_performance(step4: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8.2, 5.2), constrained_layout=True)
    for agent in AGENT_ORDER:
        subset = step4[step4["agent"] == agent]
        if subset.empty:
            continue
        summary = subset.groupby("nu")["steps"].apply(mean_ci)
        x = np.array(summary.index, dtype=float)
        means = np.array([item[0] for item in summary])
        lower = np.array([item[0] - item[1] for item in summary])
        upper = np.array([item[2] - item[0] for item in summary])
        ax.errorbar(
            x, means, yerr=np.vstack([lower, upper]),
            label=agent, capsize=3, linewidth=1.8, markersize=6,
            **STYLES[agent],
        )
    ax.set(
        xlabel="True robot slip rate (ν)",
        ylabel="Mean steps to collect all items (lower is better)",
        title="Task performance under increasing motion uncertainty",
    )
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False, ncol=2)
    fig.savefig(FIGURES / "fig_performance_vs_slip.png", dpi=220)
    plt.close(fig)


def plot_follower_identification(step4: pd.DataFrame) -> None:
    follower = step4[step4["mate"] == "follower"]
    fig, ax = plt.subplots(figsize=(8.2, 5.2), constrained_layout=True)
    for agent in AGENT_ORDER:
        if agent == "oracle":
            continue
        subset = follower[follower["agent"] == agent]
        if subset.empty:
            continue
        summary = subset.groupby("nu")["type_correct"].apply(mean_ci)
        x = np.array(summary.index, dtype=float)
        means = np.array([item[0] for item in summary])
        lower = np.array([item[0] - item[1] for item in summary])
        upper = np.array([item[2] - item[0] for item in summary])
        ax.errorbar(
            x, means, yerr=np.vstack([lower, upper]),
            label=agent, capsize=3, linewidth=1.8, markersize=6,
            **STYLES[agent],
        )
    ax.set(
        xlabel="True robot slip rate (ν)",
        ylabel="End-of-episode teammate-type accuracy",
        title="Identifying a position-reactive teammate (follower)",
        ylim=(-0.04, 1.04),
    )
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False, ncol=2)
    fig.savefig(FIGURES / "fig_follower_identification_vs_slip.png", dpi=220)
    plt.close(fig)


def parse_trajectory(value: object) -> np.ndarray:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Encountered an empty posterior trajectory.")
    try:
        trajectory = np.array([float(part) for part in value.split(";")])
    except ValueError as exc:
        raise ValueError(f"Invalid posterior trajectory: {value!r}") from exc
    if trajectory.size == 0 or not np.all(np.isfinite(trajectory)):
        raise ValueError("Posterior trajectory must contain finite values.")
    if np.any((trajectory < 0) | (trajectory > 1)):
        raise ValueError("Posterior probabilities must lie in [0, 1].")
    return trajectory


def plot_posterior_over_time(step5: pd.DataFrame) -> None:
    selected = step5[
        (step5["mate"] == "follower")
        & np.isclose(step5["nu"].astype(float), 0.3)
        & step5["agent"].isin(
            ["joint", "joint_nomask", "fixed_noise", "percep_trust", "type_only"]
        )
    ].copy()
    if selected.empty:
        raise ValueError(
            "No Step 5 rows found for follower at ν=0.3 and the selected agents."
        )

    selected["trajectory"] = selected["ptrue_traj"].map(parse_trajectory)
    fig, ax = plt.subplots(figsize=(8.2, 5.2), constrained_layout=True)

    for agent in [
        "joint", "joint_nomask", "fixed_noise", "percep_trust", "type_only"
    ]:
        trajectories = selected.loc[
            selected["agent"] == agent, "trajectory"
        ].tolist()
        if not trajectories:
            continue
        max_length = max(len(values) for values in trajectories)
        matrix = np.full((len(trajectories), max_length), np.nan)
        for row, values in enumerate(trajectories):
            matrix[row, :len(values)] = values

        counts = np.sum(np.isfinite(matrix), axis=0)
        means = np.nanmean(matrix, axis=0)
        stds = np.nanstd(matrix, axis=0, ddof=1)
        sem = np.divide(
            stds, np.sqrt(counts),
            out=np.zeros_like(stds), where=counts > 1
        )
        half_width = 1.96 * sem
        steps = np.arange(1, max_length + 1)
        style = POSTERIOR_STYLES[agent]
        ax.plot(
            steps, means, label=agent, linewidth=2.0,
            color=style["color"], linestyle=style["linestyle"],
            marker=style["marker"], markevery=style["markevery"],
            markersize=5, markerfacecolor="white", markeredgewidth=1.1,
            zorder=style["zorder"],
        )
        ax.fill_between(
            steps, np.maximum(0, means - half_width),
            np.minimum(1, means + half_width),
            color=style["color"], alpha=0.08, linewidth=0,
            zorder=style["zorder"] - 1,
        )

    ax.set(
        xlabel="Episode step",
        ylabel="Mean posterior mass on the true teammate type",
        title="Belief evolution for a follower at true slip rate ν=0.3",
        ylim=(-0.02, 1.02),
    )
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False, ncol=2)
    fig.savefig(FIGURES / "fig_follower_posterior_over_time.png", dpi=220)
    plt.close(fig)


def main() -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    step4 = load_csv(
        RESULTS / "step4_main.csv",
        {"agent", "mate", "nu", "steps", "type_correct"},
    )
    step5 = load_csv(
        RESULTS / "step5_main.csv",
        {"agent", "mate", "nu", "ptrue_traj"},
    )

    plot_performance(step4)
    plot_follower_identification(step4)
    plot_posterior_over_time(step5)

    print("Generated research figures:")
    for name in (
        "fig_performance_vs_slip.png",
        "fig_follower_identification_vs_slip.png",
        "fig_follower_posterior_over_time.png",
    ):
        print(f"  {FIGURES / name}")


if __name__ == "__main__":
    main()
