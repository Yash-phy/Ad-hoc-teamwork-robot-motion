# Research refinement log

This document records methodological, implementation, analysis, and documentation refinements made after the original report was prepared. It is intended to preserve the development history and make the path from the submitted report to a future revised report transparent.

## Version history and scope

- **Original report:** `docs/report.pdf`, dated 3 November 2026.
- **Status:** The original PDF is retained as the report submitted with graduate applications. It is not silently replaced or retroactively edited.
- **Future report:** A revised report may be prepared at the final repository-presentation stage. It should distinguish original results from later analyses and state which experiments and code versions support each claim.
- **Scope:** The project remains a simulation study of Bayesian inference over robot position, teammate type, and robot execution noise in ad hoc teamwork. Model-misspecification recovery mechanisms are outside the scope of this repository.

This is a living record. Entries describe work completed after the submitted report; they do not imply that every refinement changes the numerical results in the original report.

## 1. Original report: baseline record

The submitted report introduced a 7×7 grid-world study with four hand-coded teammate types and a robot that does not directly observe its own position. It compared a joint belief over position, teammate type, and slip rate against several baselines.

The report also documented an important failed initial design: with non-reactive teammates and exact teammate observations, the relevant belief factorized and the intended ambiguity did not arise. The environment was redesigned to include position-reactive teammate behaviour and uncertain robot self-position.

The report's principal limitations remain applicable: a small discrete simulation, hand-coded teammate policies, a hand-written planner, no physical robot or human teammates, and an incomplete literature review. The work does not claim a new general inference algorithm or verified novelty.

## 2. Mathematical and inference validation

### 2.1 Independent Bayesian update test

An independent enumeration test was added for a small 2×2 environment. It explicitly enumerates the possible executed actions, perceived actions, and position transitions, then compares the resulting posterior with the implementation of the position-aware joint filter.

**Why:** A test that merely checks normalization or plausible outputs would not independently verify the update equation.

**What it establishes:** Agreement between the implementation and an independently enumerated calculation for the tested finite case. It does not establish correctness for arbitrary models or real robot dynamics.

### 2.2 Impossible observations

The position-aware filter was changed to raise `ImpossibleObservationError` when an observation has zero likelihood under the current model, rather than silently retaining the previous belief. Non-finite normalization is also treated as an explicit numerical error.

**Why:** Silently returning a stale belief can conceal model/data inconsistencies and make downstream results misleading.

**Interpretation:** This is explicit failure handling, not an automatic recovery mechanism. The repository intentionally does not add model-misspecification recovery.

### 2.3 Boundary and observation tests

Additional tests cover execution-noise and perception-noise boundaries, wall-bump behaviour, exact and maximally noisy perception, and repeated uninformative observations.

**Why:** These cases exercise limiting conditions where transition and observation probabilities are especially easy to implement incorrectly.

### 2.4 Mathematical formulation note

The companion note [mathematical_formulation.md](mathematical_formulation.md) makes the update explicit in terms of:

- commanded action, executed action, and perceived action;
- the execution and perception likelihoods;
- the robot position transition;
- the teammate-behaviour likelihood evaluated at the hypothesised robot position;
- the optional item-pickup observation constraint; and
- posterior normalization and impossible-observation handling.

The item-pickup mask is an environment-specific source of localization information. It is not a generic property of Bayesian motion filtering and must not be presented as one.

The original submitted PDF has not been modified. The mathematical note is a post-submission clarification.

## 3. Experimental analysis and reproducibility

### 3.1 Step 4 episode pairing

The Step 4 paired bootstrap analysis was changed to match runs explicitly by teammate and seed before computing paired differences. It now rejects null keys, duplicate keys, missing matches, and missing outcome values.

**Why:** Pairing must be based on episode identity, not on the incidental row order of CSV files.

The Step 4 dataset was separately checked: it contained 12,000 rows, no duplicate `(agent, mate, nu, seed)` keys, and matching teammate/seed sets across agents at each noise level. The pairing correction therefore strengthens the analysis procedure without changing the interpretation of the existing dataset through row-order misalignment.

### 3.2 Step 5 consistency checks

The Step 5 analysis matches episodes using `(agent, mate, nu, seed)`, checks for duplicate or missing episode keys, and verifies consistency of shared outcome fields. This avoids relying on CSV row order when comparing aggregate and trajectory-level results.

### 3.3 Robustness experiment validation

The robustness datasets and their expected designs were audited.

| Dataset | Expected and observed episodes | Design validation |
|---|---:|---|
| Sensitivity experiment B | 7,680 | Complete design; 192 comparison groups with 40 episodes each |
| Model-misspecification experiment C | 5,280 | Complete design; 88 comparison groups with 60 episodes each |

The audit also checked unique episode keys and recomputed the documented group summaries from the stored CSV results.

### 3.4 Automated robustness analysis

A dedicated analysis script was added to validate the expected experiment design, check episode keys and metric values, and regenerate sensitivity and misspecification summaries from the stored CSV files.

The analysis distinguishes agents that estimate the slip rate from agents for which a slip-rate estimate is not defined. Missing `nu_mean` values for non-estimating baselines are therefore treated as expected, rather than as missing experimental outcomes.

### 3.5 Figure generation

The Step 4 performance and identification figure was regenerated from the experiment data. Its error bars are described as approximate 95% intervals calculated as 1.96 standard errors. This approximation should not be confused with the paired bootstrap confidence intervals reported for between-agent differences.

## 4. Results and interpretation clarified after the submitted report

The later checks support the numerical summaries documented in the repository. The following distinctions should be preserved in any future report.

### 4.1 Step 3 and Step 4 are separate datasets

The earlier Step 3 experiment reported a 3.6–5.4-step reduction in completion time for the joint filter relative to the type-only baseline over its tested nonzero-noise conditions.

The Step 4 main experiment reports a 3.96–5.58-step reduction for `nu >= 0.1`. Its paired 95% bootstrap confidence intervals exclude zero at all four of those nonzero noise levels.

These ranges come from different experiment datasets and must not be combined or substituted for one another without identifying the experiment.

### 4.2 Comparison with the stronger perception-trusting baseline

In the Step 4 main experiment, the joint filter reduces mean completion time relative to `percep_trust` by 2.06–5.03 steps for `nu >= 0.1`, at the tested perception-noise setting. The corresponding paired confidence intervals exclude zero.

The comparison should be described with its baseline and conditions, rather than as an unqualified general performance gain.

### 4.3 Joint inference versus environment-specific localization evidence

The ablation without item-pickup corrections helps separate two effects:

- marginalizing over uncertain robot position protects teammate-type inference; and
- item-pickup observations provide additional localization information that improves planning in this particular grid world.

The item-pickup contribution must remain explicitly identified as environment-specific. It should not be attributed to the generic joint Bayesian update.

### 4.4 Estimating the noise parameter

The fixed-noise baseline remains close to the full joint filter in task completion time. The posterior mean slip-rate estimates are biased toward the middle of the tested grid in some conditions.

Accordingly, the evidence supports the importance of modelling own-motion uncertainty more strongly than it supports a claim that accurately learning the slip rate is itself essential.

### 4.5 Statistical language

A difference between reported means is not, by itself, evidence of statistical significance. Where confidence intervals or other uncertainty estimates have not been computed for a comparison, future text should use wording such as “lower mean completion time” rather than “statistically significant improvement.”

## 5. Verification status

The following verification was reported by the project author after pulling the refinements locally:

- Full automated test suite: **91 passed**.
- Step 4 analysis completed and printed the aggregate results and paired bootstrap intervals.
- Robustness analysis validated the complete B and C episode designs.
- The Step 4 figure was regenerated and committed.

These are recorded as observed verification results, not as a claim that every future environment or regenerated dataset has been tested. Re-run the relevant commands after changing code, configurations, or result files.

Useful commands are listed in the repository [README](../README.md), including:

```bash
python -m pytest -v
python -m experiments.analyze_step4
python -m experiments.analyze_step5
python -m experiments.analyze_robustness
python -m experiments.make_figure4
```

## 6. Guidance for the future revised report

When preparing a revised report:

1. Preserve the submitted `report.pdf` unchanged as the historical application version.
2. State the scope and assumptions of the finite simulation model precisely.
3. Include the full Bayesian update and define all transition and observation terms.
4. Explain the item-pickup observation constraint separately from generic motion filtering.
5. Describe episode pairing by explicit keys and report the relevant validation checks.
6. Keep Step 3, Step 4, Step 5, sensitivity, and misspecification results clearly separated.
7. Report uncertainty for comparisons where it has actually been calculated; avoid unsupported significance language.
8. Retain negative findings, ablations, limitations, and the distinction between modelling noise and estimating its exact value.
9. Do not claim novelty, real-world generalization, or recovery from model misspecification without additional evidence.

The purpose of this log is traceability: a reader should be able to understand what the submitted report contained, what was strengthened afterward, why each refinement was made, and which claims the available evidence supports.
