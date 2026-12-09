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
experiments/    run_main, step4_robustness (B, C), analyze_*, make_figure*
tests/          66 unit tests
results/        raw CSV results and figures
docs/           report.pdf, findings, literature gap table, claims and limitations
```

## Quick start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```

## Reproduce the results
```bash
python -m experiments.run_main 100 results/step5_main.csv   # about 2 min, main comparison + per-step belief
python -m experiments.step4_robustness B                     # sensitivity (rho, number of items)
python -m experiments.step4_robustness C                     # misspecification
python -m experiments.analyze_step4
python -m experiments.analyze_step5
python -m experiments.make_figure4
```
All randomness is seeded; every agent in a comparison sees the same seeds.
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
