# Related work and provisional research gap

**Status:** focused preliminary literature map, updated December 2026. This is not a systematic review, and the candidate gap below is deliberately narrow and provisional. The entries summarize the cited papers' stated problem settings and contributions; they should not be read as proof that a topic is absent from the wider literature.

## Scope and terminology

This project studies a specific inference problem in a simulated ad hoc teamwork setting. The observing robot maintains a joint belief over its position, teammate behavioural type, and its **own** motion-execution noise:
`b_t(x, theta, nu)`.

The distinction between error sources matters:

- **Observer-robot execution uncertainty:** the ad hoc robot's commanded motion may differ from the motion it actually executes.
- **Observer-robot perception uncertainty:** the robot may misidentify which motion it executed.
- **Teammate uncertainty:** the robot does not know which behavioural policy the teammate follows.
- **Teammate execution or policy errors:** the teammate itself behaves differently from its intended or nominal policy.

These are not interchangeable. A paper that models noisy observations, or mistakes made by the observed agent, is relevant precedent but does not by itself address uncertainty in the observing robot's own actuation.

## Verified and directly relevant literature

| Work | What the cited work establishes | Relation to this project | Important distinction |
|---|---|---|---|
| Mirsky et al., [A Survey of Ad Hoc Teamwork Research](https://arxiv.org/abs/2202.10450) (2022) | Surveys the ad hoc teamwork problem, organizes its facets, and discusses open problems. | Essential field-level starting point for positioning the project and identifying relevant terminology. | A survey is a map of the field, not evidence that a narrowly defined gap is unoccupied. |
| Barrett et al., [Making Friends on the Fly: Cooperating with New Teammates](https://www.cs.utexas.edu/~pstone/Papers/bib2html/b2hd-AIJ16-Barrett.html) (Artificial Intelligence, 2016) | Introduces PLASTIC, including model- and policy-based approaches that reuse teammate knowledge and adapt to new teammates. | Foundational precedent for teammate modelling and adaptation; useful conceptual baseline for type-based inference. | The paper's stated setting assumes known environmental dynamics; it is not a model of the observer robot's latent execution noise. |
| Ribeiro et al., [Assisting Unknown Teammates in Unknown Tasks: Ad Hoc Teamwork under Partial Observability](https://arxiv.org/abs/2201.03538) (AAMAS, 2022) | Formalizes and studies ad hoc teamwork where the ad hoc agent has partial observations and cannot directly observe teammate actions or use a reward signal to learn the task. | Close precedent for reasoning about unknown teammates through indirect environmental observations. | Partial observability and unobserved teammate actions are not equivalent to explicitly estimating the observer's own actuation-noise parameter. |
| Ribeiro et al., [Making Friends in the Dark: Ad Hoc Teamwork Under Partial Observability](https://doi.org/10.3233/FAIA230486) (ECAI, 2023) | Presents a model-based approach to ad hoc teamwork under partial observability, relying on prior knowledge and observations. | Relevant to the interaction between hidden state, observations, and teammate adaptation. | The paper's abstract and stated assumptions focus on partial state observability, unavailable teammate actions, and unavailable reward; do not characterize this as observer-actuation-noise estimation. |
| Jin et al., [Decentralized Inference via Capability Type Structures in Cooperative Multi-Agent Systems](https://arxiv.org/abs/2304.13957) (2023) | Maintains beliefs over other agents' capability parameters and extends the setting to noisy observations. | Demonstrates that noisy observations have been considered in capability-aware cooperative multi-agent inference. | The modeled uncertainty concerns agents' observations and capability types; this is not evidence of the same latent observer-execution model used here. |
| Gmytrasiewicz and Doshi, [A Framework for Sequential Planning in Multi-Agent Settings](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/jair/pub/volume24/gmytrasiewicz05a.pdf) (JAIR, 2005) | Introduces interactive POMDPs, where beliefs include physical state and models of other agents, potentially with nested beliefs. | Important general formal foundation: joint reasoning about environment state and other-agent models is established prior work. | I-POMDPs are a broad framework. Their expressive capacity means this project must not claim that joint state-and-agent-model belief is itself new. The specific factorization, observer-noise parameterization, and empirical question need separate comparison. |
| Doshi and Gmytrasiewicz, [A Particle Filtering Based Approach to Approximating Interactive POMDPs](https://aaai.org/papers/00969-aaai05-153-a-particle-filtering-based-approach-to-approximating-interactive-pomdps/) (AAAI, 2005) | Develops an interactive particle-filtering approximation for I-POMDP belief systems. | Useful computational precedent for maintaining beliefs over physical and agent-model uncertainty. | It is not the same algorithm or experimental setting as this repository's finite tabular filter. |
| Ramakrishnan et al., [A Bayesian Approach to Identifying Representational Errors](https://arxiv.org/abs/2103.15171) (2021) | Introduces GEM, which infers representational limitations and other errors in an observed actor, including execution noise or systematic policy errors. | Important adjacent work because it explicitly models errors in an actor and distinguishes error sources. | GEM's target is the **observed actor's** errors. This project instead asks how the **observer robot's own** execution and perception uncertainty affect its inference about a teammate. This is a distinction in modelling target, not a claim that GEM is unrelated to noise. |

## Preliminary synthesis

The literature above establishes several ingredients that are not novel in isolation:

1. Ad hoc agents can maintain models or beliefs over unfamiliar teammates (PLASTIC and subsequent AHT work).
2. Ad hoc teamwork can be studied under partial observability and indirect evidence about teammates (ATPO and related work).
3. Multi-agent belief frameworks can jointly represent physical state and other-agent models (I-POMDPs).
4. Noisy observations and errors made by an observed actor have both been studied in adjacent multi-agent and human/robot reasoning work (CITS and GEM).

The narrower question investigated here is whether explicitly representing the **observer robot's own motion-execution uncertainty**, alongside teammate type and robot position, changes teammate-type inference and task performance when teammate behaviour is position-reactive.

Based on the sources verified for this preliminary map, this is a plausible research question worth investigating. It is **not yet a defensible novelty claim**. In particular, I-POMDPs and general POMDP/state-estimation literature are broad enough that closely related formulations may exist outside the papers listed here.

## Candidate gap — wording suitable only with qualification

A cautious formulation is:

> This project investigates a specific instance of ad hoc teamwork in which the observing robot's own motion-execution and action-perception uncertainty are represented jointly with its position and a teammate behavioural type. The experiments examine whether accounting for this observer-side uncertainty improves inference and coordination with position-reactive teammates in a controlled grid-world setting.

Do not write that this is the first method to jointly infer robot state, teammate type, and execution noise. Do not claim that prior AHT, I-POMDP, or POMDP work cannot represent such uncertainty. A defensible novelty assessment requires a systematic search and direct comparison of the closest formulations.

## Search and verification record

This revision verifies the titles, broad problem settings, and stated contributions of the eight works linked above using their arXiv records, publisher pages, or author/institutional pages. It does **not** constitute a full-text review of every paper, and it does not establish exhaustive coverage through December 2026.

The following leads from the earlier draft remain **unverified and are not used as evidence for the candidate gap**:

- OEATE (Online Estimation of Agent Types and Parameters): obtain and inspect the exact paper before describing its noise model or comparison to this project.
- HOTSPOT and related HRI platform work: identify the exact publication and inspect whether it models observer-side sensing, actuation, or both.
- The cited BToM/action-mistake workshop paper and the Zhi-Xuan et al. 2020 lead: resolve exact bibliographic details and inspect the modelled agent/error source before retaining them.
- ERR@HRI 2.0 and the Stiber et al. lead: verify the exact publication and distinguish robot-side error detection from Bayesian teammate inference.

### Next literature-review steps

1. Read the full text of the survey, PLASTIC, ATPO, CITS, I-POMDP, and GEM papers, recording exact assumptions and equations.
2. Search forward citations and later work citing ATPO, CITS, I-POMDP, and GEM, especially work on robot odometry, actuator uncertainty, action execution models, and ad hoc teamwork.
3. Search robotics literature on joint localization/odometry uncertainty and multi-agent intent or policy inference; relevant work may not use the phrase "ad hoc teamwork".
4. Compare the closest papers against this project's exact factorization and observation model, rather than relying on keyword overlap.
5. Only then decide whether a narrower novelty statement is supportable.


---

## Focused comparison of the six closest papers

This section records a closer, formulation-oriented comparison based on the accessible paper text, abstracts, and publication records reviewed for this update. Where the accessible text did not establish a detail, the table says so rather than inferring an absence. The comparison is about the modelling target and inference structure, not merely whether a paper contains the words "noise" or "belief".

### 1. PLASTIC — Barrett et al. (2017)

**Problem and representation.** PLASTIC addresses adaptation to previously unfamiliar teammates by reusing models or policies learned from earlier teammates or supplied by experts. PLASTIC-Model constructs models of teammate behaviour and uses online planning; PLASTIC-Policy selects among previously learned cooperative policies. Its stated setting assumes knowledge of environmental dynamics and prior experience with other teammates.

**Overlap.** It is a central AHT precedent for maintaining and exploiting hypotheses about teammate behaviour. It motivates a type/model-based baseline and makes clear that identifying a teammate model is not itself a new contribution.

**Difference relevant here.** The paper's stated focus is modelling and adapting to the teammate, not jointly estimating the observing agent's own executed motion and action-perception reliability as latent variables. The environmental dynamics are assumed known in the described setting. This is not a claim that PLASTIC could never be extended with actuator uncertainty.

**Implication.** Position the type-only baseline as a simplified teammate-inference approach in the PLASTIC tradition, not as a reimplementation of PLASTIC.

### 2. ATPO — Ribeiro et al. (2022)

**Problem and representation.** ATPO formalizes ad hoc teamwork under partial observability, where the ad hoc agent must assist unknown teammates performing an unknown task. It uses a Bayesian online prediction algorithm and relies on environmental observations to infer the task; teammate actions and an environment reward signal are unavailable.

**Overlap.** This is close in the evidence channel: the learner must infer hidden teammate-related information from indirect observations of the environment. It is a stronger comparator than fully observable type-inference work when discussing uncertainty in what the learner observes.

**Difference relevant here.** The central uncertainty is partial observability of the environment and unknown task/teammate behaviour. The available description does not establish a latent model of the ad hoc agent's own command-to-execution transition, nor joint estimation of that transition parameter with its position and teammate type.

**Implication.** The project should distinguish *not seeing the teammate's action* from *mis-executing or mis-perceiving its own action*. These are different likelihood pathways.

### 3. Making Friends in the Dark — Ribeiro et al. (2023)

**Problem and representation.** This paper gives a formal AHT-under-partial-observability setting and a model-based approach using prior knowledge and partial observations. Its defining assumptions include a partially observable environment, unavailable teammate actions, and no reward signal for learning the task from scratch. It reports evaluation over 70 POMDPs from 11 domains.

**Overlap.** It is a particularly relevant AHT formulation for hidden environmental state and inference from observations rather than directly observed teammate actions.

**Difference relevant here.** The paper's stated setting does not, in the sources inspected here, establish the specific observer-side action pipeline used in this repository:
`command u_t -> executed action a_t -> perceived action o_t`,
with a latent execution parameter `nu` jointly inferred with robot position and teammate type. Do not conclude that its underlying POMDP machinery could not be extended to represent actuator uncertainty.

**Implication.** Compare the observation model and transition model directly when reading the full paper. A generic partial-observability model may absorb uncertainty into transition/observation kernels without making it an explicitly estimated latent variable.

### 4. Capability Type Structures — Jin et al. (2023)

**Problem and representation.** This work studies ad hoc teamwork among agents with differing computational capabilities. It maintains beliefs over other agents' capability parameters and introduces capability type structures to avoid constructing an infinite hierarchy of beliefs. The authors also extend their techniques to settings where agents' observations are noisy.

**Overlap.** It is a direct precedent for Bayesian inference over teammate-related latent properties in cooperative multi-agent settings, and it explicitly includes noisy observations. This means the project must not claim that noisy-observation teammate inference is unexplored.

**Difference relevant here.** The latent property of interest is teammate capability, and the noisy-observation extension concerns agents' observations. The abstract and material inspected do not establish the observer robot's own command-to-executed-action uncertainty as a separate latent parameter jointly inferred with its physical position and teammate type. That distinction requires full-text equation-level verification before making a stronger statement.

**Implication.** This is one of the most important papers to read in full. Determine precisely whose observation is noisy, what is observed, and whether the observation noise is known, fixed, or inferred.

### 5. Interactive POMDP — Gmytrasiewicz and Doshi (2005)

**Problem and representation.** I-POMDPs extend POMDPs by including models of other agents in the interactive state. The paper defines a POMDP transition kernel \`T_i(s',a_i,s)\` and observation kernel \`O_i(s',a_i,o_i)\`, and gives the standard Bayesian state-belief update. Interactive beliefs then combine physical state and models of other agents, potentially including beliefs and capabilities.

**Overlap.** This is the broadest framework-level precedent. It establishes both stochastic action consequences/observations in POMDPs and joint beliefs over physical state and other-agent models. In its tiger-domain example, the paper explicitly compares a POMDP with a static transition-noise factor against an I-POMDP that models the other agent explicitly.

**Difference relevant here.** The paper's noise example represents an external agent's influence as a known noise factor folded into the transition model; it does not estimate a latent parameter describing the observing agent's own command-to-executed-action reliability. The standard POMDP transition kernel could encode stochastic consequences of the observer's actions, and the observation kernel could encode noisy observations, but this is representational capacity—not a demonstrated method for jointly identifying an unknown observer-side execution-noise parameter, robot position, and teammate type in the present AHT setting.

**Implication.** We must acknowledge that POMDP/I-POMDP machinery can represent stochastic transitions and observations, and I-POMDPs can jointly model physical state and other agents. Any contribution must be framed as the explicit latent parameterization, finite filtering implementation, and empirical study, not as inventing stochastic action models or joint beliefs.

### 6. GEM — Ramakrishnan et al. (2021)

**Problem and representation.** GEM is a Bayesian generative model for identifying representational errors from an actor's behaviour. It distinguishes representational limitations ("blind spots") from non-representational errors, including execution noise and systematic policy errors. The actor may be a simulated agent, robot, or human.

**Overlap.** GEM is a direct precedent for Bayesian reasoning about execution errors from observed behaviour. It is particularly important because it prevents an overly broad claim that Bayesian inference over execution errors is new.

**Difference relevant here.** GEM's target is the actor being observed: it diagnoses errors in that actor's representation or execution. This repository's question concerns uncertainty in the observing robot's own action execution/perception and how that uncertainty affects inference about a separate teammate. The observer/observed distinction is meaningful, but it does not by itself establish algorithmic novelty.

**Implication.** Explain the different causal graphs and inference targets. Also investigate whether GEM or its follow-on work has been extended to multi-agent settings where the observer's own action errors affect its interpretation of another agent.

## Cross-paper comparison

| Work | Main inferred quantity | Partial/noisy observation | Execution-error target | Explicit joint inference of observer execution noise + teammate type? |
|---|---|---|---|---|
| PLASTIC | Teammate model / policy | Not the central stated contribution | Not the central stated contribution | Not established in inspected material |
| ATPO (2022) | Task / teammate-related behaviour | Partial environment observations; teammate actions unavailable | Not established in inspected material | Not established |
| Making Friends in the Dark (2023) | Task and teammate-related information | Partial environment observations; teammate actions unavailable | Not established in inspected material | Not established |
| CITS (2023) | Teammate capability | Noisy observations explicitly considered | Noisy observation, not shown here to be observer actuator error | Not established; requires equation-level full-text check |
| I-POMDP (2005) | Physical state and other-agent models | POMDP observation uncertainty | General transition models can represent dynamics uncertainty | Framework can potentially represent it; not a direct empirical match |
| GEM (2021) | Actor representational and execution errors | Inference from observed actor behaviour | Primarily the observed actor | Different target; not established as observer-side noise plus teammate inference |

"Not established" means the sources inspected for this comparison did not demonstrate that exact combination. It does **not** mean the paper proves the combination impossible or that no related work exists.

## Current assessment

The closest conceptual overlaps are different in important ways:

- **PLASTIC and ATPO/Making Friends in the Dark** are the closest AHT comparisons for teammate modelling and indirect evidence.
- **CITS** is especially relevant to noisy observations during teammate/capability inference.
- **I-POMDP** is the strongest general framework-level challenge to any claim that joint beliefs over world state and other-agent models are novel.
- **GEM** is the strongest adjacent precedent for Bayesian inference over execution errors, but its target is the observed actor rather than the observer's own action pipeline.

The defensible contribution at this stage is therefore an **empirical and modelling investigation**: in a controlled grid-world AHT setting, explicitly including the observer's own execution and action-perception uncertainty in a finite joint filter can change how position-reactive teammate types are inferred and how well the agent coordinates. The existing experiments support claims about this testbed only. They do not establish generality, a new general Bayesian framework, or priority over all related work.

## Full-text checks still required before a novelty claim

1. **CITS:** inspect the exact noisy-observation likelihood and determine whether noise is attached to the observing agent, all agents, or the environment; check whether any agent's action execution is noisy.
2. **ATPO and Making Friends in the Dark:** inspect transition and observation kernels to see whether agent action uncertainty is assumed known, absorbed into dynamics, or explicitly inferred.
3. **I-POMDP:** identify the modelling assumptions under which an agent's own transition uncertainty can be included in its physical-state model, and distinguish representational possibility from the problem solved in the paper.
4. **GEM:** inspect the generative model and causal structure; search for extensions where an observer's own motor uncertainty affects the interpretation of another actor.
5. **PLASTIC:** verify the exact assumptions around known environmental dynamics and the model likelihood used for teammate identification.
6. Search forward citations and adjacent robotics literature using terms such as *odometry uncertainty*, *actuation uncertainty*, *self-motion uncertainty*, *action execution model*, *joint localization and intent inference*, and *observer-side dynamics uncertainty*.

Until these checks are complete, retain the provisional wording above and avoid "first", "novel framework", or "no prior work" claims.


## Equation-level findings from the focused full-text checks

This subsection records several important clarifications obtained by inspecting the mathematical/model sections rather than relying on abstracts.

### CITS: noisy observations are explicitly modelled, but not as a latent self-actuation parameter

Section 4.2.2 states that each player's observations of the game state may be independently noisy and that players may use private value functions. The paper bounds the discrepancy between noisy state/value estimates by a known constant \(\epsilon\). Section 4.2.3 then explains that explicitly incorporating the exact noise distribution into Bayesian updates would be impractical in its setting because it induces an infinite hierarchy and requires knowing the noise distribution. The authors instead use tempered updates based on action loss and a temperature schedule.

Crucially, the experiments state that agents have complete knowledge of the environment and of the actions taken by the other player. The paper's noise is therefore not the same as the repository's observer-side command-to-execution uncertainty. However, it is a close precedent for the broader phenomenon that noisy state information can distort teammate/capability inference and that hard updates can be brittle.

**Correction to the earlier draft:** it was too vague to say only that CITS considers "noisy observations". Its exact treatment is bounded disagreement in state observations and private value estimates, with tempered capability-belief updates—not a latent observer actuation-noise posterior.

### I-POMDP: stochastic transition and observation kernels are already standard

The 2005 paper defines the POMDP transition kernel \(T_i\) and observation kernel \(O_i\), and gives the Bayesian belief update over physical state. It then extends the state representation to include models of other agents. It also discusses a "POMDP with noise" where an external agent's influence is folded into a static transition model, contrasting this with explicit modelling of that other agent in an I-POMDP.

This establishes that stochastic action consequences, noisy observations, and joint beliefs over physical state and other-agent models are all established concepts. It does **not** demonstrate the specific inference task in this repository: estimating a latent parameter for the observing robot's own action-execution channel jointly with its position and teammate type. A known stochastic transition kernel is not the same as identifying an unknown transition/noise parameter online.

### GEM: latent execution noise is inferred, but for the observed actor

GEM explicitly estimates the actor's blind-spot vector and execution-noise parameter from demonstrations. Its paper reports that execution-noise estimation can be difficult: in one gridworld experiment, the true actor noise was 10%, but the most likely inferred value was 40%; the authors discuss the need for regularization and informative priors. They also show that modelling noise can improve blind-spot inference when action demonstrations are noisy.

This is a useful methodological warning for our own project: posterior estimates of execution noise should not be treated as automatically calibrated merely because the model includes a noise variable. Our results should continue to report estimation error and performance separately.

### ATPO: partial observability is a different uncertainty channel

The full ECAI paper specifies that the environment state is partially observable, teammate actions are unavailable, and the ad hoc agent has no reward signal for learning the task. It uses prior POMDP models and histories of environmental observations to infer task and teammate behaviour. This is strong precedent for teammate inference from indirect evidence, but its stated problem is not explicit inference of the observer's own command-to-execution noise.

## Revised synthesis and research implication

The equation-level comparison strengthens the following careful assessment:

- **CITS** is a close precedent for capability/teammate inference under noisy state observations. Its noise model and tempered update are different from explicit online inference over the observer's own motion-execution parameter.
- **I-POMDP/POMDP** provides the general probabilistic machinery for stochastic transitions, observations, and beliefs over physical state plus other-agent models. Our work cannot claim those foundations as novel.
- **GEM** already infers latent execution noise, but attributes it to the actor being observed and uses demonstration/error-label evidence; it does not solve the observer's self-motion uncertainty coupled to teammate inference.
- **ATPO** addresses partial observability and indirect teammate evidence, not the same observer-side action execution channel.

The defensible research question is consequently narrower than the original gap statement: **in this controlled AHT setting, does explicitly estimating the observing robot's own motion-execution uncertainty, jointly with its position and a position-reactive teammate type, improve teammate inference and coordination compared with filters that omit or mis-handle that observer-side uncertainty?**

This is an empirical question supported by the current testbed experiments. It is not yet a claim of a new general framework or priority over all related work.
