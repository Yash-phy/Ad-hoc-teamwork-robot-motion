# ahtnoise: Disambiguating Teammate Behaviour and Robot Motion Error in Ad Hoc Teamwork

[![Tests](https://github.com/Yash-phy/Ad-hoc-teamwork-robot-motion/actions/workflows/tests.yml/badge.svg)](https://github.com/Yash-phy/Ad-hoc-teamwork-robot-motion/actions/workflows/tests.yml)
![Python 3.11](https://img.shields.io/badge/Python-3.11-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

**A simulation study of how an observing robot's own motion uncertainty can distort its inference about a position-reactive teammate.**

In ad hoc teamwork, a robot must infer how an unfamiliar teammate behaves while coordinating without a pre-agreed protocol. But an unexpected teammate action is not necessarily evidence of a different teammate policy: the observing robot may itself have moved differently from commanded, or may have mis-perceived its own executed motion.

This project studies that ambiguity in a controlled grid world. It implements a finite Bayesian filter over the robot's **own position**, **teammate type**, and **own execution-noise parameter**, and compares it with noise-unaware and dead-reckoning baselines.

> **Scope:** This is a simulation study, not a new general inference framework. The filter is a finite instance of established Bayesian / interactive-POMDP-style belief updating. The project investigates the empirical consequences of explicitly representing observer-side motion uncertainty in this setting; it does not establish a verified novelty claim.

## Research question

**When a teammate's behaviour depends on the observing robot's true position, how does uncertainty in the robot's own motion execution and self-perception affect teammate-type inference and task performance?**

The latent belief is

$$
b_t(x,\theta,\nu)
= P(x_t=x,\theta,\nu \mid h_t).
$$

where $x$ is the robot's true position, $\theta$ is the teammate type, and $\nu$ is the robot's execution-noise parameter. The filter marginalizes over the unobserved executed action when updating this joint belief.

## Inference pipeline

The commanded action is not assumed to be the action that actually occurred. The filter reasons over possible executed actions, noisy self-observations, position transitions, and the likelihood of the teammate's movement under each hypothesized robot position and teammate type.

```mermaid
flowchart TD
    A["Commanded action uₜ"] --> B["Execution model P(aₜ | uₜ, ν)"]
    B --> C["Executed action aₜ"]
    C --> D["Noisy self-perception P(oₜ | aₜ, ρ)"]
    C --> E["Robot position transition P(xₜ₊₁ | xₜ, aₜ)"]
    D --> F["Joint Bayesian update"]
    E --> F
    G["Teammate movement observation"] --> H["Teammate likelihood L(θ | xₜ)"]
    H --> F
    I["Previous belief bₜ(x, θ, ν)"] --> F
    F --> J["Posterior bₜ₊₁(x, θ, ν)"]
    J --> K["Position-aware planning"]
```

The optional item-pickup observation constraint provides additional localization information in this particular simulator. It is analyzed separately from the motion-filter update and disabled in the no-item-fix ablation. See the [mathematical formulation](docs/mathematical_formulation.md) for the complete update and implementation correspondence.

## Key findings

<sub>All results below are from the simulated environments and tested conditions described in the documentation.</sub>

| Finding | Result |
|---|---|
| **Follower identification** | Type-only accuracy falls from **0.98** at zero slip to **0.01** at slip parameter $\nu=0.4$; the joint filter stays around **0.98–0.99**. |
| **Task completion** | For $\nu \geq 0.1$, the joint filter reduces mean completion time by **3.96–5.58 steps** versus type-only inference in the Step 4 main experiment. All four paired 95% bootstrap intervals exclude zero. |
| **Stronger baseline** | Against perception-trusting dead reckoning, the reduction is **2.06–5.03 steps** at $\rho=0.2$, $\nu \geq 0.1$. |
| **Time-resolved evidence** | For the follower at $\nu=0.3$, joint-filter posterior mass on the true type rises from **0.83** at step 3 to **0.98** at step 9; type-only falls from **0.69** to **0.34**. |
| **What contributes to the gain** | A fixed-noise filter remains within about **0.5 steps** of the joint filter. About **2.4 steps** of the planning gain come from simulator-specific item-pickup localization corrections. |

At $\nu=0$, type-only inference is marginally faster by 0.09 steps; performance claims above are therefore explicitly limited to the tested nonzero-slip conditions.

### Main experiment figure

![Step 4 performance and follower identification](docs/figures/fig_step4_performance_and_identification.png)

*The left panel shows task completion averaged over four teammate types; the right panel shows end-of-episode identification for the position-reactive follower. Error bars show approximate 95% intervals calculated as 1.96 standard errors.*

### Research figure gallery

The following figures provide complementary views of the main experimental results.

**Task performance versus motion uncertainty**

![Task performance versus slip rate](docs/figures/fig_performance_vs_slip.png)

*Mean task-completion steps across teammate types as the true motion-slip parameter increases. Lower is better.*

**Follower identification versus motion uncertainty**

![Follower identification accuracy versus slip rate](docs/figures/fig_follower_identification_vs_slip.png)

*End-of-episode teammate-type identification accuracy for the position-reactive follower.*

**Posterior evolution over time**

![Follower posterior probability over time](docs/figures/fig_follower_posterior_over_time.png)

*Mean posterior probability assigned to the true follower type over time at true slip parameter ν = 0.3. Distinct line styles and markers distinguish the closely overlapping joint, joint_nomask, and fixed_noise methods.*

All intervals in these figures are descriptive mean ± 1.96 standard errors. They are not paired-bootstrap confidence intervals. The generation script is `experiments/make_research_figures.py`.

### Robustness experiments

Two additional designs test sensitivity and model misspecification:

- **Sensitivity (B):** 7,680 episodes across four self-perception-noise settings, three item counts, four teammate types, and four agents.
- **Misspecification (C):** 5,280 episodes across six conditions, including an out-of-grid slip rate, wrong slip mode, perception-noise mismatch, and an unseen teammate type.

The joint filter has lower mean completion time than the two noise-unaware baselines in the tested conditions. The misspecification contrasts are descriptive mean differences; paired confidence intervals are not reported for experiment C. Full results and qualifications are in [Step 4 findings](docs/findings_step4.md).

## Repository structure

```text
ahtnoise/
  env/          Grid world, slip-noise model, partial observations
  teammates/    Hand-coded teammate policies
  inference/    Type-only and position-aware Bayesian filters
  agents/       Planner and compared agent variants
  runner.py     Episode runner
experiments/    Main simulations, robustness, analysis, figure generation
tests/          Automated unit and experiment-analysis tests
results/        Recorded CSV experiment outputs
docs/
  figures/      Generated result figures
  findings_*.md Experiment findings and analysis
  mathematical_formulation.md
  claims_and_limitations.md
  related_work_gap.md
  reproducibility.md
  research_refinement_log.md
  report.pdf    Original project report (earlier version)
```

## Getting started

### Environment and tests

Reference CI environment: Ubuntu with Python 3.11. Dependency ranges are declared in `requirements.txt`; they are compatibility bounds, not a fully pinned lockfile.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -v
```

Run `python -m pytest -v` to execute the current test suite. The GitHub Actions badge above reports the current workflow status.

For environment details and reproducibility caveats, see [Reproducibility](docs/reproducibility.md).

## Reproducing the experiments

Run commands from the repository root. The main comparison uses 100 paired episodes per agent / teammate / noise condition.

```bash
python -m experiments.run_main 100 results/step4_main.csv
python -m experiments.run_main 100 results/step5_main.csv
python -m experiments.analyze_step4
python -m experiments.analyze_step5
python -m experiments.make_figure4
python -m experiments.make_research_figures
```

The focused figure script writes three separate plots under `docs/figures/`: task performance versus slip rate, follower identification versus slip rate, and the time-resolved posterior on the true follower type. These use descriptive mean ± 1.96 standard-error intervals; they are not paired-bootstrap intervals.

The Step 4 analysis matches paired runs by episode identity and rejects missing, duplicate, or null keys before computing paired bootstrap intervals. Step 5 matches episodes by agent, teammate, noise level, and seed, then checks shared outcome fields. Neither analysis relies on CSV row order.

Run the robustness designs and their analysis with:

```bash
python -m experiments.step4_robustness B
python -m experiments.step4_robustness C
python -m experiments.analyze_robustness
```

The robustness analyzer validates the expected episode design and regenerates summaries from the CSV files; it does not rerun simulations. Design sizes are 40 episodes per condition for B and 60 for C. The scripts use fixed seeds, but bit-for-bit identity across software and hardware environments is not guaranteed.

**Important:** experiment commands overwrite their configured result files. Preserve copies of previously analyzed CSVs before regenerating them. `results/step3_main.csv` is retained as an earlier experiment with a teammate set that was later revised; it should not be conflated with the Step 4 dataset.

## Documentation

| Document | What it contains |
|---|---|
| [Architecture and inference flow](docs/architecture.md) | How the simulator, belief filters, agents, and experiments connect |
| [Mathematical formulation](docs/mathematical_formulation.md) | Joint Bayesian update, likelihood terms, and simulator-specific item-pickup constraint |
| [Step 3 findings](docs/findings_step3.md) | Initial experiments and the redesign that exposed the relevant ambiguity |
| [Step 4 findings](docs/findings_step4.md) | Main results, sensitivity analysis, and model-misspecification experiments |
| [Step 5 findings](docs/findings_step5.md) | Time-resolved posterior evidence |
| [Claims and limitations](docs/claims_and_limitations.md) | Supported conclusions and claims the data do not support |
| [Related-work review](docs/related_work_gap.md) | Focused, non-systematic literature comparison; novelty remains unverified |
| [Reproducibility](docs/reproducibility.md) | Reference environment, dependencies, CI, and rerun guidance |
| [Research refinement log](docs/research_refinement_log.md) | Post-submission methodological, implementation, and analysis refinements |
| [Revised research report — PDF](docs/report_v2.pdf) | Final, formatted 13-page research report |
| [Editable research report](docs/report_v2.md) | Markdown source for the revised report |
| [Original project report](docs/report.pdf) | Earlier version of the project report; retained unchanged for reference |
| [Citation metadata](CITATION.cff) | Machine-readable citation metadata for the repository |

## Limitations

The study uses one 7 × 7 grid world, hand-coded stochastic teammates, and a hand-written planner. It does not include learned teammate models, continuous robot dynamics, physical-robot experiments, or human teammates. The teammate library is limited, and some types (notably nearest and splitter) remain confusable. The item-pickup localization factor is specific to this simulator. The literature review is targeted rather than systematic, so the novelty of the research question has not been established.

## Citing this project

The repository includes [`CITATION.cff`](CITATION.cff) with machine-readable citation metadata. If you use the implementation or results, cite the repository and identify the commit or release used.

## Author

**Yash Sharma** · Independent research project · 2026

## License

MIT — see [LICENSE](LICENSE).
