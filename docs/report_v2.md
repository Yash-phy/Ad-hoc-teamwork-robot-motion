# Observer-Side Motion Uncertainty in Ad Hoc Teamwork: Joint Bayesian Inference of Robot Position, Teammate Type, and Execution Noise

**Yash Sharma**  
Independent research project · December 2026

---

## Abstract

An ad hoc robot must coordinate with an unfamiliar teammate without relying on a pre-agreed team policy. A central difficulty is deciding whether an observed deviation reflects the teammate's behaviour or uncertainty in the observing robot itself. This distinction becomes important when teammate behaviour depends on the robot's actual position: if the robot's commanded motion differs from its executed motion, and its self-perception is noisy, the teammate's action may be interpreted under an incorrect estimate of the robot's location.

This report studies that ambiguity in a controlled, discrete grid-world environment. The observing robot maintains a finite Bayesian belief over its own position, the teammate's behavioural type, and its own motion-execution noise parameter. The update marginalizes over the unobserved executed action and combines an execution model, a self-perception model, a position transition, and a position-conditioned teammate-action likelihood. We compare this joint filter with type-only inference, a perception-trusting dead-reckoning baseline, a fixed-noise filter, an ablation without item-pickup localization evidence, and an oracle reference.

In the main simulation, type-only inference becomes unreliable for a position-reactive follower as motion slip increases: its end-of-episode identification accuracy falls from 0.98 at zero slip to 0.01 at the highest tested slip setting. The joint filter maintains follower identification around 0.98–0.99 across the tested slip values. For nonzero slip settings in the Step 4 main experiment, it also reduces mean task-completion time by 3.96–5.58 steps relative to type-only inference; the paired 95% bootstrap intervals exclude zero for these four comparisons. Time-resolved results show that, for the follower at true slip parameter 0.3, posterior mass on the true type rises from 0.83 at step 3 to 0.98 at step 9 for the joint filter, while it falls from 0.69 to 0.34 for type-only inference.

Ablations show that the planning gain should not be attributed entirely to joint filtering: approximately 2.4 steps of the observed gain in the principal decomposition come from item-pickup localization cues specific to this simulator. A fixed-noise filter remains within about 0.5 steps of the full joint filter, so the experiments provide stronger evidence for representing uncertainty in the robot's own position than for the necessity of accurately estimating the slip parameter itself. Sensitivity and model-misspecification experiments provide additional, descriptive evidence across perception-noise levels, item counts, and altered model conditions. The study is limited to a small simulated domain and does not establish real-robot generalization or a novel general inference framework.

**Keywords:** ad hoc teamwork; Bayesian inference; robot localization; motion uncertainty; teammate modelling; partial observability

---

## 1. Introduction

Ad hoc teamwork concerns an agent's ability to cooperate with previously unfamiliar teammates, often without a shared history or an agreed coordination protocol. To act effectively, an ad hoc robot must infer how its teammates behave from the evidence available during interaction. This is difficult even when the robot observes its environment accurately. It becomes more difficult when the robot's own actions and state estimates are uncertain.

Consider a robot that commands a movement but does not execute that movement reliably. It may slip, remain in place, or move in a different direction. Its perception of the executed motion may also be noisy. If a teammate chooses actions based on the robot's actual position, then the teammate's behaviour is coupled to a state that the observing robot does not know exactly. A robot that ignores this uncertainty can explain an unexpected teammate action by selecting the wrong teammate model.

This project studies the following question:

> **When a teammate's behaviour depends on the observing robot's true position, how does uncertainty in the robot's own motion execution and self-perception affect teammate-type inference and task performance?**

The question separates three sources of uncertainty that are easy to conflate:

1. **Teammate uncertainty:** the robot does not know which behavioural policy the teammate follows.
2. **Observer-side execution uncertainty:** the robot's executed motion may differ from its command.
3. **Observer-side self-perception uncertainty:** the robot may misidentify the motion it executed.

The implemented filter represents the robot's position, teammate type, and execution-noise parameter jointly. It does not assume that the commanded action is the action that occurred. Instead, it marginalizes over possible executed actions and updates the robot's belief using its self-observation and the teammate's movement.

The study makes an empirical contribution rather than proposing a new general probabilistic framework. Bayesian state estimation, teammate modelling, and joint beliefs over physical and agent-related variables have established precedents in POMDP and interactive-POMDP research. The specific aim here is to examine the consequences of explicitly representing observer-side motion uncertainty in a controlled ad hoc teamwork setting with position-reactive teammates.

### 1.1 Summary of contributions

The report makes four bounded contributions:

- It specifies and implements a finite Bayesian filter over the observing robot's position, teammate type, and own execution-noise parameter.
- It tests how ignoring observer-side motion uncertainty affects inference about a position-reactive teammate, using type-only and perception-trusting baselines.
- It separates the effect of joint position-aware filtering from an additional item-pickup localization cue through an ablation.
- It reports sensitivity, misspecification, and time-resolved analyses, together with limitations and reproducibility checks.

These contributions describe the implemented model and experiments. They are not a claim of priority or novelty over the wider literature.

## 2. Related work

Ad hoc teamwork research studies cooperation with teammates whose policies or capabilities are not known in advance. Mirsky et al. provide a broad survey of the field and its problem dimensions [1]. Barrett et al.'s PLASTIC framework is a foundational example of adapting to unfamiliar teammates using previously acquired models or policies [2]. More recent work considers ad hoc teamwork under partial observability, where an agent may have to infer teammate-related information from environmental observations rather than directly observed actions [3, 4].

The present study is also connected to Bayesian models of physical state and other-agent uncertainty. Interactive POMDPs extend POMDP state representations to include models of other agents and their beliefs [5]. Particle-filtering approaches have been developed to approximate such interactive belief systems [6]. These frameworks establish that uncertainty over physical state and other-agent models can be represented jointly; the current project does not claim that joint Bayesian representation itself is new.

Several adjacent works make the distinction between the source of uncertainty especially important. Jin et al. study capability-type inference in cooperative multi-agent systems and include settings with noisy observations [7]. Ramakrishnan et al.'s GEM framework uses Bayesian inference to identify representational errors in an observed actor, including execution noise [8]. GEM's target is the observed actor's errors, whereas this project focuses on how the observing robot's own motion execution and self-perception affect its inference about a separate teammate.

A closer formulation-level comparison is provided by Nikolaidis et al., who maintain a joint belief over a human teammate's behavioural mode and adaptability in shared autonomy [9]. Their formulation conditions human-action likelihoods on robot configuration, but treats robot configuration as observable and its transition as deterministic in the MOMDP model described. The current project instead maintains a latent belief over the observing robot's own position and execution-noise hypothesis.

Recent multi-robot intention-prediction work by Verhees et al. uses Bayesian goal hypotheses and human tracking, and explicitly discusses how robot-pose uncertainty could propagate into intention prediction when moving from fixed cameras to mobile robots [10]. Their reported experiments use fixed cameras and known static robot poses. This work is relevant precedent for the coupling between pose uncertainty and intent prediction, but it does not evaluate the observer-side stochastic command-to-execution model studied here.

Taken together, these papers establish that teammate modelling, partial observability, Bayesian intention inference, and uncertainty in physical state are all established research areas. The narrower empirical question in this project is how a finite representation of the observing robot's own execution uncertainty, combined with its position belief and a position-reactive teammate type, affects inference and coordination in this particular simulator. The literature review is focused rather than systematic. It does not establish that this question or a closely related formulation is novel.

## 3. Problem formulation

### 3.1 Environment and agents

The environment is a discrete 7 × 7 grid world containing four items. An observing robot and a teammate act in the same environment. The robot must collect the items while coordinating with a teammate whose behavioural type is initially unknown.

The teammate library contains four types:

- **nearest:** a policy that selects behaviour based on proximity to available items;
- **follower:** a position-reactive policy whose behaviour depends on the observing robot's position;
- **splitter:** a position-reactive policy with a different allocation tendency;
- **random:** a stochastic baseline policy.

The original design also considered a yielding type, but it was dropped because it was difficult to distinguish from nearest in this environment. In the revised experiments, the follower provides the clearest test of the central ambiguity: its action likelihood changes with the observing robot's true position.

The robot's movement is subject to stochastic execution error, parameterized by a slip/noise variable \(\nu\). The robot also receives a noisy self-perception of its executed movement, parameterized by \(\rho\). The commanded action, executed action, and perceived action are therefore distinct variables.

### 3.2 Latent variables and observations

Let:

- \(x_t\): the observing robot's true position at time \(t\);
- \(\theta\): the teammate's behavioural type;
- \(\nu\): the observing robot's execution-noise parameter;
- \(u_t\): the robot's commanded action;
- \(a_t\): the action actually executed by the robot;
- \(o_t\): the robot's noisy perception of its executed action;
- \(y_{t+1}^{\mathrm{mate}}\): the observed teammate movement;
- \(h_t\): the observation-action history available to the robot.

The teammate type and execution-noise parameter are treated as fixed within an episode. The robot maintains the joint belief

$$
b_t(x,\theta,\nu)
= P(x_t=x,\theta,\nu\mid h_t).
$$

The model is finite and discrete: positions, teammate types, execution-noise hypotheses, and candidate actions are enumerated by the filter.

### 3.3 Teammate likelihood

The teammate likelihood is conditioned on a hypothesized robot position:

$$
L_t(\theta\mid x)
= P(y_{t+1}^{\mathrm{mate}}\mid x,\theta,h_t).
$$

This dependence is central. For a position-reactive teammate, the probability of its observed movement changes with the hypothesized location of the observing robot. If the observer substitutes an incorrect point estimate for its position, it may assign high likelihood to the wrong teammate type.

## 4. Bayesian inference method

### 4.1 Factorization and update

The filter uses four model terms:

- \(P(a\mid u_t,\nu)\): probability of executing action \(a\) given command \(u_t\) and execution-noise hypothesis \(\nu\);
- \(P(o_t\mid a,\rho)\): probability of perceiving \(o_t\) given executed action \(a\) and self-perception noise \(\rho\);
- \(P(x'\mid x,a)\): robot position transition;
- \(L_t(\theta\mid x)\): likelihood of the teammate's observed movement under hypothesized robot position and teammate type.

Before applying the optional item-pickup observation constraint, the unnormalized posterior is

$$
\tilde b_{t+1}(x',\theta,\nu)
=
\sum_x b_t(x,\theta,\nu)L_t(\theta\mid x)
\sum_a P(a\mid u_t,\nu)
P(o_t\mid a,\rho)P(x'\mid x,a).
$$

The normalized posterior is

$$
b_{t+1}(x',\theta,\nu)
=
\frac{\tilde b_{t+1}(x',\theta,\nu)}
{\sum_{\bar x,\bar\theta,\bar\nu}
\tilde b_{t+1}(\bar x,\bar\theta,\bar\nu)}.
$$

The update sums over the previous robot position and the unobserved executed action. It therefore does not equate the command with the action that occurred. The teammate likelihood is evaluated at the hypothesized previous robot position because the reactive teammate policies depend on that position.

The filter is exact for the finite model represented by these factors and assumptions. This statement concerns the implementation of the specified discrete model; it does not imply that the model captures real robot dynamics or that its assumptions are valid outside the simulator.

### 4.2 Item-pickup localization constraint

The full `joint` agent can apply an additional observation factor:

$$
\tilde b^{\,\mathrm{mask}}_{t+1}(x',\theta,\nu)
=
M_t(x')\tilde b_{t+1}(x',\theta,\nu),
$$

where \(M_t(x')\) is a binary constraint derived from item-pickup observations. In this grid world, if an item disappears and the teammate was not at that item's cell, the robot must have collected it; the observation can therefore constrain the robot's position. Conversely, if an item remains, the robot cannot be at its cell under the simulator's observation rules.

This is additional localization information supplied by the environment. It is not a generic consequence of Bayesian motion filtering and should not be assumed available in another domain. The `joint_nomask` ablation disables this factor to isolate its contribution.

If the normalizing constant is zero, the implementation raises `ImpossibleObservationError` rather than silently retaining a stale belief. This is explicit failure handling, not an automatic model-recovery mechanism.

### 4.3 Compared agents

The experiments compare the following variants:

| Agent | Description |
|---|---|
| `oracle` | Reference agent with privileged access to the true teammate type and relevant state information. |
| `joint` | Position-aware joint filter over position, teammate type, and execution noise, with item-pickup localization evidence. |
| `joint_nomask` | Joint filter with the item-pickup localization constraint disabled. |
| `fixed_noise` | Position-aware filter with execution noise fixed rather than inferred. |
| `percep_trust` | Dead-reckoning baseline that uses perceived executed motion. |
| `type_only` | Teammate-type inference without the joint position/noise belief; it does not use the same position-aware filtering. |

These agents do not have identical information or assumptions. In particular, `joint` versus `joint_nomask` isolates the item-pickup cue, while `joint` versus `fixed_noise` probes the additional value of estimating the noise parameter.

## 5. Experimental design and analysis

### 5.1 Main Step 4 experiment

The main Step 4 comparison uses 100 paired episodes per agent, teammate, and noise condition. The primary environment uses a 7 × 7 grid, four items, and self-perception noise \(\rho=0.2\). The tested execution-noise settings span zero through 0.4. Task performance is measured by the number of steps required to complete the task; lower is better. Teammate identification is measured by whether the agent's maximum a posteriori (MAP) teammate type is correct.

Step 4 analysis matches episodes by explicit identity keys (agent, teammate, noise condition, and seed) rather than relying on CSV row order. The analysis rejects duplicate, missing, or null keys before computing paired differences. Paired bootstrap intervals are used for the principal between-agent comparisons.

### 5.2 Time-resolved Step 5 analysis

Step 5 records the posterior probability assigned to the true teammate type at successive time steps. It uses 100 paired episodes per cell at \(\rho=0.2\). The main time-resolved example is the follower at true \(\nu=0.3\).

At each time step, the reported mean is computed over episodes with a recorded posterior at that step. Episodes that have already terminated do not contribute to later time points, so the sample count can decrease over time. The time-resolved means and plotted intervals are descriptive; they are not paired-bootstrap confidence intervals.

### 5.3 Robustness experiments

Two additional designs evaluate sensitivity and model misspecification:

- **Experiment B (sensitivity):** 7,680 episodes across four self-perception-noise settings, three item counts (2, 4, and 6), four teammate types, four agents, and 40 episodes per comparison cell.
- **Experiment C (misspecification):** 5,280 episodes across six conditions, four agents, and 60 episodes per comparison cell. Conditions include a well-specified model, true slip outside the filter grid, a wrong slip mode, underestimated or overestimated self-perception noise, and an unseen teammate type.

The stored datasets were checked for expected design sizes, complete comparison groups, and unique episode keys. Experiment C results are reported as descriptive mean differences: paired confidence intervals and significance tests are not reported for that design.

## 6. Results

### 6.1 Main finding: follower inference under motion uncertainty

For the position-reactive follower, type-only inference deteriorates as the robot's slip parameter increases. Its end-of-episode identification accuracy falls from 0.98 at \(\nu=0\) to 0.01 at \(\nu=0.4\). The position-aware joint filter remains around 0.98–0.99 across the tested slip values.

This contrast is consistent with the proposed ambiguity. When the robot's own position is uncertain, the follower's movement can be misinterpreted if the robot evaluates the teammate likelihood under an incorrect position estimate. The joint filter preserves a distribution over possible positions and marginalizes over the executed action, allowing the teammate likelihood to be evaluated across plausible observer states.

The result is specific to the follower and the tested environment. It should not be generalized to every teammate type. Random behaviour is comparatively easy to identify in this library, while nearest and splitter remain confusable even in low-noise conditions.

![Follower identification accuracy versus motion slip](figures/fig_follower_identification_vs_slip.png)

*Figure 1. End-of-episode follower identification accuracy as the true slip parameter increases.*

### 6.2 Task completion

In the Step 4 main experiment, for each tested nonzero slip setting (\(\nu\geq0.1\)), the joint filter reduces mean completion time by 3.96–5.58 steps relative to `type_only`. All four paired 95% bootstrap intervals for these comparisons exclude zero.

Against the stronger `percep_trust` baseline, the joint filter reduces mean completion time by 2.06–5.03 steps at \(\rho=0.2\) for \(\nu\geq0.1\); the corresponding paired intervals exclude zero. At \(\nu=0\), `type_only` is marginally faster by approximately 0.09 steps. Thus the performance statement is limited to the tested nonzero-slip conditions rather than presented as an unconditional advantage.

The main result figure reports mean completion steps across the four teammate types and follower identification separately. Its error bars are approximate 95% intervals calculated as 1.96 standard errors. These descriptive intervals are distinct from the paired-bootstrap intervals used for between-agent differences.

![Task performance versus motion slip](figures/fig_performance_vs_slip.png)

*Figure 2. Mean task-completion steps across teammate types as motion slip increases; lower is better.*

![Step 4 performance and follower identification](figures/fig_step4_performance_and_identification.png)

*Figure 3. Main Step 4 performance and follower-identification comparison. Error bars are approximate 95% intervals based on 1.96 standard errors.*

### 6.3 Decomposing the planning gain

At true \(\nu=0.3\), the Step 4 decomposition gives the following mean completion times:

| Agent | Mean steps |
|---|---:|
| `type_only` | 20.47 |
| `percep_trust` | 18.14 |
| `joint_nomask` | 17.82 |
| `joint` | 15.47 |
| `oracle` | 14.23 |

The successive differences suggest that using the perceived move instead of the command accounts for about 2.3 steps; the probabilistic joint filter without item-pickup fixes accounts for about 0.3 additional steps in this decomposition; and the item-pickup localization constraint accounts for about 2.4 steps. The remaining gap between `joint` and the oracle is about 1.2 steps.

The decomposition therefore separates two effects. Marginalizing over position uncertainty is important for protecting teammate-type inference. The additional item-pickup observations provide a substantial planning benefit in this particular simulator. The latter must not be attributed to the generic Bayesian update.

### 6.4 Does estimating the slip parameter matter?

The `fixed_noise` agent remains within approximately 0.5 completion steps of the full `joint` agent in the reported comparisons. The joint agent's posterior-mean slip estimate is also biased toward the middle of the tested grid: for true values 0, 0.1, 0.2, 0.3, and 0.4, the reported means are approximately 0.07, 0.17, 0.23, 0.27, and 0.30.

These findings caution against presenting accurate estimation of \(\nu\) as the central demonstrated benefit. The results more strongly support representing the uncertainty in the robot's own position and motion pathway than they support the necessity of learning the exact execution-noise parameter online.

### 6.5 Time-resolved posterior evidence

For the follower at true \(\nu=0.3\), the mean posterior mass assigned to the true type evolves as follows:

| Agent | Step 3 | Step 6 | Step 9 | Reaches 0.9 in an episode |
|---|---:|---:|---:|---:|
| `joint` | 0.83 | 0.96 | 0.98 | 98% |
| `joint_nomask` | 0.83 | 0.96 | 0.98 | 99% |
| `fixed_noise` | 0.82 | 0.96 | 0.98 | 98% |
| `percep_trust` | 0.75 | 0.68 | 0.49 | 87% |
| `type_only` | 0.69 | 0.56 | 0.34 | 76% |

The joint filter's posterior becomes more concentrated on the true follower type as evidence accumulates. In contrast, the type-only and perception-trusting methods assign progressively less mass to the true type in this condition. This illustrates how motion and self-perception errors can accumulate into misleading teammate evidence.

The table's denominator varies with time because terminated episodes no longer contribute. The values are therefore descriptive time-indexed averages, not estimates over an identical fixed cohort at every step. The `identified` column is the share of episodes in which the posterior on the true type reaches 0.9 at least once; it is not the same metric as end-of-episode MAP accuracy.

![Time-resolved posterior probability](figures/fig_follower_posterior_over_time.png)

*Figure 4. Mean posterior probability assigned to the true follower type over time at true slip parameter 0.3. Curves for the three position-aware variants overlap closely in later steps.*

For the splitter, all agents achieve only about 0.83–0.89 posterior mass at step 9 in the reported settings, including at zero slip. This confusion is associated with the similarity of the hand-coded nearest and splitter policies, not evidence that motion uncertainty uniquely causes the problem. The random type is comparatively easy to identify.

### 6.6 Sensitivity to self-perception noise and item count

Experiment B varies self-perception noise \(\rho\), item count, teammate type, and agent. At \(\rho=0\), the `joint`, `joint_nomask`, and `percep_trust` agents have the same mean completion time (13.68) in the reported comparison. With perfect self-perception, there is no perception ambiguity for these methods to resolve.

At \(\rho=0.2\), 0.5, and 0.8, the joint filter's mean completion-time advantage over `percep_trust` is 3.04, 4.01, and 4.03 steps, respectively. Averaged across the tested perception-noise values, the advantage of `joint` over `type_only` is 5.80 steps with two items, 5.33 with four items, and 4.79 with six items. The item-pickup mask contributes approximately 1.7–2.3 steps across item counts in this design.

These are results for the tested combinations in this simulator. The diminishing advantage over type-only as item count increases is consistent with additional item observations supplying more localization information, but it should not be interpreted as a general scaling law.

### 6.7 Model-misspecification experiment

Experiment C tests six conditions: well specified, true slip outside the filter grid, wrong slip mode, underestimated self-perception noise, overestimated self-perception noise, and an unseen teammate type. The joint agent has lower observed mean completion time than both noise-unaware baselines in each reported condition. For example, under the out-of-grid slip condition, the mean difference is 0.80 steps in favour of `joint` over `percep_trust`; in the well-specified condition it is 2.84 steps.

The results indicate that the observed advantage persists in these particular misspecification tests, although it can shrink. They are descriptive comparisons over 60 episodes per cell. No paired confidence intervals or significance tests are reported for experiment C, so the differences should not be described as statistically significant or as evidence of general robustness.

For the unseen-type condition, the joint agent maps the unseen yielding type to nearest in 59 of 60 episodes and to splitter once. The unseen farthest type is mapped most often to random (38 of 60), with the remaining episodes split between splitter and nearest. These mappings illustrate the limitations of the finite teammate library; they are not a mechanism for learning new teammate policies.

## 7. Discussion

The experiments illustrate a specific failure mode in teammate inference: evidence about another agent can become misleading when the observer's own state and action execution are uncertain. The effect is especially visible when the teammate's policy is reactive to the observer's actual position. A point estimate derived from commanded motion, or from noisy perceived motion without a coherent position belief, can make the teammate appear to follow a different policy.

The joint filter addresses this by carrying a distribution over the observer's possible positions and execution-noise hypotheses. The teammate likelihood is evaluated under each hypothesized position, and uncertainty over executed actions is marginalized. In the tested follower condition, this is associated with substantially better type identification and task performance than the noise-unaware baselines.

The ablations qualify the interpretation. First, the item-pickup observation constraint supplies additional localization information and accounts for a substantial part of the planning gain in this simulator. Second, the fixed-noise filter performs close to the full joint filter, suggesting that the value of the model is not primarily attributable to precise online estimation of the slip parameter. Third, the time-resolved posterior results show a meaningful difference between the joint and noise-unaware methods for the follower, but they do not establish that the same behaviour will occur for arbitrary teammate policies.

The study therefore supports a narrow conclusion: in this controlled environment, explicitly representing uncertainty in the observing robot's own motion and position can protect inference about a position-reactive teammate. It does not establish a general solution to ad hoc teamwork under robot motion uncertainty.

## 8. Limitations and threats to validity

Several limitations constrain the conclusions.

1. **Small discrete environment.** The experiments use a single 7 × 7 grid world with four items. Continuous robot dynamics, complex maps, and realistic navigation constraints are not represented.
2. **Hand-coded teammate library.** The teammate types are predefined policies. The study does not learn a teammate model from an open-ended policy space. Nearest and splitter are sometimes confusable, and the dropped yielding type was difficult to distinguish from nearest.
3. **Reactive-teammate dependence.** The central ambiguity is most visible for position-reactive teammates. In the earlier non-reactive design with exact teammate observations, the joint belief factorized and joint and type-only inference produced effectively identical teammate posteriors. The current result should not be generalized to non-reactive teammates.
4. **Environment-specific localization cue.** Item-pickup observations constrain robot position in this simulator. This cue contributes to planning performance and may not exist in other tasks.
5. **Noise-grid and model assumptions.** The main filter uses a finite set of noise hypotheses. The misspecification experiment explores selected violations, not the full range of possible dynamics or perception errors.
6. **Noise-parameter estimation.** The posterior mean of the slip parameter is biased toward the grid middle in some conditions, and the fixed-noise baseline remains close in task performance. Accurate online estimation of the noise parameter is not established as necessary.
7. **Statistical scope.** Paired bootstrap intervals are available for the principal Step 4 comparisons. The robustness experiment C and time-resolved posterior summaries are descriptive and should not be given inferential interpretations beyond their reported analyses.
8. **No physical-robot or human-subject evaluation.** All results are from simulation with hand-coded teammates and a hand-written planner. The study does not establish generalization to real robots, human teammates, or larger environments.
9. **Preliminary related-work review.** The literature review is targeted, not systematic. It does not establish novelty or priority.

## 9. Reproducibility and implementation verification

The repository includes the simulator, inference code, experiment scripts, stored CSV results, figure-generation scripts, automated tests, and a continuous-integration workflow. The reference CI environment is Ubuntu with Python 3.11; dependency ranges are declared in `requirements.txt`, rather than frozen as an exact lockfile.

The implementation was checked against an independent enumeration of the Bayesian update in a small environment. Additional tests cover impossible observations, execution- and perception-noise boundaries, wall-bump behaviour, and experiment-analysis validation. The project author reported 91 passing automated tests, and the latest verified GitHub Actions run at the time of the repository audit also reported 91 passing tests on Python 3.11.

The Step 4 analysis validates episode pairing by explicit keys. The robustness datasets were checked against their expected designs: 7,680 episodes for experiment B and 5,280 for experiment C, with complete comparison groups and unique episode keys. The analysis scripts regenerate summaries from stored CSV files; the robustness analyzer does not rerun the simulations.

For reproducibility, the repository retains the recorded CSV datasets and documents commands for running the experiments and tests. Fixed seeds improve repeatability but do not guarantee bit-for-bit identity across software and hardware environments. Re-running experiment scripts overwrites configured result files, so the existing data should be preserved before regeneration.

## 10. Conclusion

This report examined how uncertainty in an observing robot's own motion can affect its inference about a position-reactive teammate. A finite Bayesian filter over robot position, teammate type, and execution-noise hypotheses was compared with noise-unaware and dead-reckoning baselines in a controlled grid-world simulation.

For the follower teammate, type-only identification deteriorated sharply as slip increased, while the joint filter maintained accuracy around 0.98–0.99. The joint filter also reduced mean completion time relative to type-only and perception-trusting baselines under the tested nonzero-slip conditions. Time-resolved posterior analysis showed that the joint filter accumulated useful evidence about the follower, whereas the noise-unaware methods could become increasingly confident in an incorrect interpretation.

The results require important qualifications. Item-pickup observations account for a substantial part of the planning gain in this environment, and a fixed-noise filter performs close to the full joint filter. The experiments are limited to a small discrete simulation and a hand-coded teammate library. They do not establish real-world generalization or a novel general inference framework.

The principal conclusion is therefore empirical and bounded: **in this simulated ad hoc teamwork setting, accounting for uncertainty in the observing robot's own motion and position can materially improve inference about a position-reactive teammate.**

---

## References

[1] R. Mirsky, I. Carlucho, A. Rahman, E. Fosong, W. Macke, M. Sridharan, P. Stone, and S. V. Albrecht. *A Survey of Ad Hoc Teamwork Research*. In D. Baumeister and J. Rothe (eds.), **Multi-Agent Systems. EUMAS 2022**, Lecture Notes in Computer Science, vol. 13442, pp. 275–293. Springer, 2022. https://doi.org/10.1007/978-3-031-20614-6_16

[2] S. Barrett, A. Rosenfeld, S. Kraus, and P. Stone. *Making Friends on the Fly: Cooperating with New Teammates*. **Artificial Intelligence**, 242, pp. 132–171, 2017. https://doi.org/10.1016/j.artint.2016.10.005

[3] J. G. Ribeiro, C. Martinho, A. Sardinha, and F. S. Melo. *Assisting Unknown Teammates in Unknown Tasks: Ad Hoc Teamwork under Partial Observability*. arXiv:2201.03538, 2022. https://arxiv.org/abs/2201.03538

[4] J. G. Ribeiro, C. Martinho, A. Sardinha, and F. S. Melo. *Making Friends in the Dark: Ad Hoc Teamwork Under Partial Observability*. In **ECAI 2023**, Frontiers in Artificial Intelligence and Applications, 2023. https://doi.org/10.3233/FAIA230486

[5] P. J. Gmytrasiewicz and P. Doshi. *A Framework for Sequential Planning in Multi-Agent Settings*. **Journal of Artificial Intelligence Research**, 24, pp. 49–79, 2005. https://doi.org/10.1613/jair.1579

[6] P. Doshi and P. J. Gmytrasiewicz. *A Particle Filtering Based Approach to Approximating Interactive POMDPs*. In **Proceedings of the 20th National Conference on Artificial Intelligence (AAAI-05)**, 2005. https://aaai.org/papers/00969-aaai05-153-a-particle-filtering-based-approach-to-approximating-interactive-pomdps/

[7] C. Jin, Z.-W. Hong, F. Arthaud, I. Orzech, and M. Rinard. *Decentralized Inference via Capability Type Structures in Cooperative Multi-Agent Systems*. arXiv:2304.13957, 2023. https://arxiv.org/abs/2304.13957

[8] R. Ramakrishnan, V. Unhelkar, E. Kamar, and J. Shah. *A Bayesian Approach to Identifying Representational Errors*. arXiv:2103.15171, 2021. https://arxiv.org/abs/2103.15171

[9] S. Nikolaidis, Y. X. Zhu, D. Hsu, and S. Srinivasa. *Human-Robot Mutual Adaptation in Shared Autonomy*. In **Proceedings of the ACM/IEEE International Conference on Human-Robot Interaction (HRI)**, pp. 294–302, 2017. https://doi.org/10.1145/2909824.3020252

[10] E. Verhees, S. van der Vorst, J. Elfring, M. Reniers, R. van de Molengraft, and E. Torta. *Predicting and Sharing of Multi-Human Intentions in Multi-Robot Systems: A Bayesian Approach*. **International Journal of Social Robotics**, 18, article 43, 2026. https://doi.org/10.1007/s12369-026-01382-2

## Report status and provenance

This manuscript is the revised research report based on the repository's post-submission refinements and recorded experiment outputs. The original `docs/report.pdf` is retained unchanged. Step 3, Step 4, Step 5, sensitivity, and misspecification results are distinct analyses and are identified separately in the text. The related-work review is focused rather than systematic and does not support a novelty or priority claim.

Bibliographic metadata has been checked against publisher, proceedings, and author-hosted records where available. References [3] and [7] are cited as arXiv manuscripts. The numerical results are transcribed from the repository's verified analyses; if underlying CSV files are regenerated, all reported numbers and figures should be revalidated before publication.

### Building the PDF

The Markdown manuscript is the editable source. From the repository root, install Pandoc and a LaTeX distribution (for example, MacTeX on macOS), then run:

```bash
pandoc docs/report_v2.md \\
  --from markdown+tex_math_dollars \\
  --pdf-engine=xelatex \\
  --resource-path=docs \\
  --toc \\
  -o docs/report_v2.pdf
```

The command resolves the figures relative to `docs/` and preserves mathematical notation. Review the generated PDF for page breaks, figure placement, and table layout before committing it. The original `docs/report.pdf` should remain unchanged.