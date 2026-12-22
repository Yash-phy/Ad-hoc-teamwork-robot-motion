# ahtnoise: Disambiguating Teammate Behavior and Robot Motion Error in Ad Hoc Teamwork

A small simulation study. In ad hoc teamwork a robot infers what kind of teammate it has from the
teammate's behaviour. If the robot's *own* motion is noisy and only noisily perceived, a surprising
teammate action may be caused by the robot's own error. This repository contains a grid-world
simulator, a joint Bayes filter over (own position, teammate type, slip rate), several baselines, and
the experiments and report built on them.

**Full report:** [docs/report.pdf](docs/report.pdf)

## Key results (simulation only, 100 paired episodes per condition)
- For a position-reactive teammate, noise-unaware type inference collapses (identification accuracy 0.98 to 0.01
  as slip rate goes 0 to 0.4), and its belief gets *worse* with more evidence.
- The joint filter keeps identification near 0.98 and finishes 2 to 5 steps faster than the baselines.
- The advantage survives moderate model misspecification.
- Inferring the slip rate itself adds little; about 2.4 of the planning-gain steps come from item-pickup
  position fixes specific to this environment.
- The method is a special case of an interactive-POMDP belief update. The contribution is the question and the
  controlled analysis, not a new algorithm. Novelty of the question has **not** been verified by a full literature review.

![Performance and identification](docs/figures/fig_step4_performance_and_identification.png)

## Repository layout
```
ahtnoise/
  env/          grid world, slip-noise model, partial observations
  teammates/    teammate type library (nearest, follower, splitter, random, ...)
  inference/    Bayes filters (type-only; position-aware joint filter)
  agents/       oracle, joint, joint-without-item-fixes, fixed-noise, perception-trusting, type-only
  runner.py     episode runner (agent assumptions can differ from the truth)
experiments/    simulation, robustness, analysis, and figure-generation scripts
tests/          79 automated tests
results/        raw CSV results and figures
docs/           report, findings, literature gap table, claims and limitations
```

## Quick start
Run from the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -v
```

## Reproduce the main results

The main comparison uses 100 paired episodes for each agent/teammate/noise condition.
Run the simulation twice with the same episode count and output paths: the first file is used
for Step 4 aggregate analysis, and the second also stores per-step belief trajectories for Step 5.

```bash
python -m experiments.run_main 100 results/step4_main.csv
python -m experiments.run_main 100 results/step5_main.csv
python -m experiments.analyze_step4
python -m experiments.analyze_step5
python -m experiments.make_figure4
```

The Step 5 analysis matches episodes by (agent, teammate, noise level, seed), checks for missing
or duplicate episodes, and verifies that all shared outcome fields agree. It does not rely on CSV
row order.

## Reproduce the robustness experiments

```bash
python -m experiments.step4_robustness B
python -m experiments.step4_robustness C
python -m experiments.analyze_robustness
```

The analysis command validates the complete expected episode design, checks metrics and
missing or duplicate episode keys, then regenerates the sensitivity and misspecification
summaries directly from the CSV files. It does not rerun the simulations.

These commands regenerate the sensitivity (B) and model-misspecification (C) datasets at
`results/step4_B.csv` and `results/step4_C.csv`. The scripts use fixed seeds; the episode counts
are 40 per condition for B and 60 per condition for C. Re-run the corresponding analyses/report
checks after regenerating these datasets before treating regenerated numbers as verified.

All randomness is seeded; every agent in a comparison sees the same seeds.
The commands overwrite the corresponding result files. Run them from the repository root.
`results/step3_main.csv` is from an earlier teammate set (including a type later dropped) and is kept for the record.

## Documentation
- [docs/claims_and_limitations.md](docs/claims_and_limitations.md): what the data do and do not support
- [docs/related_work_gap.md](docs/related_work_gap.md): partial literature table (to be verified)
- [docs/findings_step3.md](docs/findings_step3.md), [findings_step4.md](docs/findings_step4.md), [findings_step5.md](docs/findings_step5.md): development log of results

## Limitations
One small grid world, hand-coded teammates, hand-written planner, no learning, no real robot or humans,
partial literature search.

## Author
Yash Sharma, independent work (2026).

## License
MIT (see LICENSE).
