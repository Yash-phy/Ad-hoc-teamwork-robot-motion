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


---

## Adjacent robotics literature: self-motion uncertainty, localization, and intent inference

The AHT papers above are not the only relevant literature. A second search branch is necessary because robotics papers may discuss the same underlying uncertainty without using the term *ad hoc teamwork*. In particular, work on action/actuator models, odometry, localization, and intent inference provides important adjacent foundations.

### 1. Stone et al. — From Pixels to Multi-Robot Decision-Making: A Study in Uncertainty (2006)

[Robotics and Autonomous Systems, DOI: 10.1016/j.robot.2006.05.010](https://doi.org/10.1016/j.robot.2006.05.010)

This is a particularly relevant robotics precedent. The paper explicitly identifies uncertainty in a robot's sensor model, action model, and location. Its ASAMI method learns sensor and actuator/action models from observations and commanded motion, while Monte Carlo localization maintains a probability distribution over the robot's pose. The paper also studies planning and decision-making under the resulting uncertainty in a collaborative and adversarial multi-robot setting.

**Overlap.** It directly establishes that a robot's own action model can be uncertain, that this uncertainty propagates into self-localization, and that action and sensor models can be learned. It is closer to our observer-side motion uncertainty than the AHT papers discussed above.

**Difference.** The work focuses on learning/calibrating the robot's own sensor and actuator models and using them for localization and planning. It does not, in the inspected sections, jointly infer a discrete teammate behavioural type whose action likelihood depends on the observer's uncertain position.

**Implication.** We must not imply that modelling the observer's own action uncertainty or propagating it into localization is new. The narrower question is how this self-motion uncertainty affects inference about another agent's behaviour, particularly when that behaviour is position-reactive.

### 2. Street, Mansouri, and Lacerda — Formal Modelling for Multi-Robot Systems Under Uncertainty (2023)

[Current Robotics Reports, DOI: 10.1007/s43154-023-00104-0](https://doi.org/10.1007/s43154-023-00104-0)

This review distinguishes outcome uncertainty, partial observability, temporal uncertainty, and uncertainty caused by robot interactions. It notes that stochastic action outcomes can arise from navigation failures and that imperfect localization and sensing lead robots to maintain beliefs over the true state and other robots.

**Overlap.** It provides a useful taxonomy for describing the uncertainty sources in our project and emphasizes the modelling trade-off between faithful execution dynamics and tractable multi-robot models.

**Difference.** It is a formal-modelling review, not a method for online inference of observer-side execution-noise parameters coupled to teammate behavioural types.

**Implication.** Use its taxonomy to distinguish execution-outcome uncertainty from partial observability and temporal uncertainty in the report. Do not conflate all three under the generic label "robot noise".

### 3. Panigrahi and Bisoy — Localization Strategies for Autonomous Mobile Robots: A Review (2021/2022)

[Journal of King Saud University Computer and Information Sciences, DOI: 10.1016/j.jksuci.2021.02.015](https://doi.org/10.1016/j.jksuci.2021.02.015)

This review surveys probabilistic localization, Markov localization, Kalman filtering, SLAM, and other approaches. It explains that odometry and sensor information are combined to track robot position and that uncertainty in motion can cause position uncertainty to grow.

**Overlap.** It reinforces the established relationship between uncertain motion, odometry, and self-localization.

**Difference.** It does not address teammate-type inference or ad hoc teamwork as its central problem.

**Implication.** It is background for the localization component, not a direct novelty comparator.

### 4. Jain and Argall — Recursive Bayesian Human Intent Recognition in Shared-Control Robotics (IROS 2018)

[IEEE/RSJ IROS, DOI: 10.1109/IROS.2018.8593811](https://doi.org/10.1109/IROS.2018.8593811)

This work formulates human goal/intent inference as recursive Bayesian filtering. It combines contextual observations with goal-directed user actions and maintains a posterior over candidate goals as new evidence arrives.

**Overlap.** It is a useful precedent for Bayesian inference of another agent's intent from observed actions, including uncertainty over the inferred goal.

**Difference.** Its focus is shared-control human intent inference, not the observer robot's own uncertain action execution jointly estimated with its pose and the human's intent. The paper does not establish the exact observer-side execution-noise coupling investigated here.

**Implication.** It supports the general idea of probabilistic intent inference from behaviour, but it is not a direct comparison for the self-motion uncertainty mechanism.

### 5. Farinelli et al. — Dealing with Perception Errors in Multi-Robot System Coordination (IJCAI 2007)

[IJCAI 2007 proceedings](https://www.ijcai.org/proceedings/2007/337)

This paper addresses sensing uncertainty at the coordination level. Robots attach information about the environmental features that triggered an activity to coordination messages; later information from the team can be combined to re-evaluate the expected utility of an ongoing action.

**Overlap.** It establishes that perception errors can affect multi-robot coordination decisions and that uncertainty can be handled at the coordination layer.

**Difference.** It does not estimate the observer's own motion-execution parameter or jointly infer a teammate behavioural type using a Bayesian filter of the form used in this project.

**Implication.** It is relevant background for the consequences of perception errors in coordination, but not a direct algorithmic comparator.

## What this second literature branch changes

The self-motion/localization literature makes one point especially clear: **observer-side action-model uncertainty and its effect on self-localization are established robotics problems**. Stone et al. (2006) is a particularly important precedent because it covers action-model uncertainty, sensor-model uncertainty, probabilistic localization, and multi-robot decision-making in one system.

The more specific question remaining for this project is the coupling between that observer-side uncertainty and inference about another agent:

- The robot's commanded action is not necessarily the executed action.
- The robot's perception of its own execution may also be uncertain.
- This changes its belief over its own position.
- If teammate behaviour is position-reactive, uncertainty in the robot's position changes the likelihood assigned to the teammate's observed behaviour.
- The project asks whether estimating the observer-side motion-noise hypothesis jointly with position and teammate type improves inference and task performance in the testbed.

This is a plausible intersection of established research areas. The papers reviewed here do not establish that the intersection is novel; a broader search is still required, especially for joint localization-and-intent estimation, belief-space planning with other-agent models, and multi-robot state estimation under uncertain odometry.

## Updated gap statement

A cautious statement that reflects both literature branches is:

> Prior work has studied ad hoc teammate modelling, inference under partial or noisy observations, Bayesian estimation of execution errors in observed actors, and probabilistic modelling of a robot's own action and localization uncertainty. This project studies their intersection in a controlled ad hoc teamwork setting: it explicitly represents the observing robot's motion-execution uncertainty alongside its position and a position-reactive teammate type, and evaluates how that representation affects teammate inference and coordination.

This is a statement of the project's scope and research question, not a claim of priority or a first-of-its-kind method.

## Search limitations and next checks

The sources above were checked at the abstract and selected full-text-section level. The Stone et al. paper was inspected particularly closely for its action-model learning, localization, and planning sections. The Street et al. and Panigrahi–Bisoy papers are reviews and should be used for taxonomy and references, not as primary evidence of a specific inference method.

Before a novelty statement is attempted, search and inspect primary papers on:

1. Joint localization and human/robot intent inference where the observer's own odometry or action model is uncertain.
2. Multi-robot belief-space planning with uncertain self-motion and explicit models of teammate policies.
3. Bayesian online identification of a robot's own actuator dynamics while simultaneously estimating another agent's goals, policy, or type.
4. Ad hoc teamwork under uncertain transition models, including papers that treat transition uncertainty as known, unknown, or learnable.
5. Follow-on work citing Stone et al. (2006), CITS, GEM, and the AHT partial-observability papers.

The present search is a targeted scoping search, not a systematic review. Search terms, databases, date cut-offs, inclusion criteria, and citation chaining would need to be documented for a systematic claim.


---

## Focused search: joint localization, intent-model uncertainty, and multi-robot state estimation

A further targeted search examined whether robotics work combines uncertain robot localization with inference about another agent's intent or policy. The results identify useful adjacent formulations, but do not yet establish the exact three-way combination in this project.

### 1. Fisac et al. — Confidence-Aware Prediction for Real-Time Collision Avoidance (2019)

[The International Journal of Robotics Research, DOI: 10.1177/0278364919859436](https://doi.org/10.1177/0278364919859436)

This work models a human's motion as intent-driven and maintains a Bayesian belief over a parameter \(\beta\) controlling the entropy/rationality of the robot's model of human action selection. When observed motion is poorly explained by the current model, the inferred model confidence changes. The paper couples this confidence-aware prediction with reachability-based robust planning and a bound on the robot's tracking error.

**Overlap.** This is a particularly relevant precedent for online Bayesian estimation of uncertainty in another agent's behavioural model, and for coupling prediction uncertainty with robust robot motion planning.

**Difference.** The latent parameter describes uncertainty in the *human action-choice model* (how predictable/rational the human is), not uncertainty in the observing robot's own command-to-executed-action channel. The tracking-error bound is used for robust planning; it is not the same as a jointly inferred self-motion noise parameter coupled to teammate type and robot position.

**Implication.** We should distinguish uncertainty about the teammate's policy from uncertainty about the observer's own actuation. Both can affect action interpretation, but they are different latent variables and causal mechanisms.

### 2. Wan et al. — Distributed Simultaneous Localization and Mapping for Mobile Robot Networks via Hybrid Dynamic Belief Propagation (2017)

[International Journal of Distributed Sensor Networks, DOI: 10.1177/1550147717726715](https://doi.org/10.1177/1550147717726715)

This work estimates robot poses and landmark positions jointly in a multi-robot network. It fuses each robot's odometry with relative robot-robot and robot-landmark distance/angle measurements, represents the joint belief using a factor graph, and performs online distributed belief propagation.

**Overlap.** It is a clear precedent for joint probabilistic estimation involving multiple robot poses and odometry uncertainty. It reinforces that uncertainty in one robot's motion can be handled within a joint state-estimation problem.

**Difference.** The inferred variables are robot and landmark states; the paper's stated problem is cooperative localization/SLAM, not inference of another robot's behavioural policy or teammate type. It does not establish the observer-side execution-noise-plus-teammate-type combination studied here.

**Implication.** Joint localization is established. Our comparison must focus on whether and how a localization belief is coupled to a behavioural likelihood for another agent, rather than on joint state estimation alone.

### 3. Jain and Argall — Recursive Bayesian Human Intent Recognition in Shared-Control Robotics (IROS 2018)

[IEEE/RSJ IROS, DOI: 10.1109/IROS.2018.8593811](https://doi.org/10.1109/IROS.2018.8593811)

The paper maintains a posterior over candidate human goals. Its recursive update combines goal-transition probabilities with likelihoods of multiple observations; in its action-based model, human control inputs are treated as goal-directed actions with adjustable Boltzmann rationality.

**Overlap.** This is a direct precedent for Bayesian inference over another agent's intent from action evidence. The action likelihood depends on the robot configuration and candidate goal, so the state used to interpret the action matters.

**Difference.** In the inspected formulation, the robot configuration is used as an input to the human-action likelihood; the paper does not establish joint inference of uncertain observer pose, observer actuation noise, and human goal. It also addresses shared-control human intent rather than ad hoc teammate-type inference.

**Implication.** This paper makes the role of state uncertainty especially important to check: if the observer's pose is uncertain, an action likelihood conditioned on a single estimated configuration may be misspecified. Our project explicitly carries a position belief into the teammate likelihood.

### 4. Tchuiev and Indelman — Epistemic Uncertainty-Aware Semantic Localization and Mapping for Inference and Belief Space Planning (2021; journal publication 2023)

[Artificial Intelligence, DOI: 10.1016/j.artint.2023.103903](https://doi.org/10.1016/j.artint.2023.103903) · [arXiv version](https://arxiv.org/abs/2105.12359)

This work maintains a joint distribution over robot and object poses and a posterior over object-class probabilities, accounting for classifier epistemic uncertainty and localization uncertainty. It develops Multi-Hybrid and Joint Lambda Pose representations and extends them to belief-space planning.

**Overlap.** It is a strong precedent for coupling localization uncertainty with another latent inference quantity, rather than performing classification using a single point estimate of pose. It is relevant to the general methodological principle behind the current project: uncertainty in robot pose can affect the interpretation of observations.

**Difference.** The additional latent quantity is object class and classifier uncertainty, not another agent's policy or behavioural type. The paper's focus is semantic SLAM and belief-space planning, not ad hoc teamwork or observer action-execution identification.

**Implication.** We should not claim that joint localization-plus-latent-inference is novel. The specific question is what changes when the latent variable is a position-reactive teammate policy and the observer's own transition uncertainty is also estimated.

### 5. Wan et al. and related multi-robot belief-space work: what it does and does not establish

The multi-robot localization literature confirms that a joint belief over robot poses can be maintained using odometry and relative measurements. Other belief-space planning work studies planning under localization and model uncertainty. These are relevant foundations, but a joint belief over several physical states is not automatically a model of teammate intent. The comparison must ask whether the observation likelihood includes the other agent's policy and whether the observer's own action model is a latent, online-inferred quantity.

## Updated three-factor comparison

| Literature strand | Observer pose uncertainty | Other-agent intent/type belief | Observer's own execution-noise parameter inferred online |
|---|---|---|---|
| Multi-robot SLAM / belief propagation (e.g. Wan et al.) | Yes | Not the central inferred quantity | Odometry is used; explicit latent actuation-noise identification is not established by the cited abstract |
| Bayesian human intent inference (Jain & Argall) | Robot configuration is used in the likelihood | Yes, goal posterior | Not established |
| Confidence-aware human motion prediction (Fisac et al.) | Robot tracking uncertainty is considered in planning | Yes, human action-model parameter | No; the latent parameter concerns the human action model |
| Semantic SLAM and belief-space planning (Tchuiev & Indelman) | Yes | Object class, not teammate type | No; classifier epistemic uncertainty is inferred |
| Current project | Yes, finite discrete position belief | Yes, discrete teammate type | Yes, discrete observer-side motion-noise hypothesis |

This table is a comparison of the specific formulations described in the cited sources, not an exhaustive classification of each paper's full capabilities. In particular, a general POMDP or factor-graph framework may be extensible beyond the concrete problem each paper evaluates.

## What can be concluded now

The literature review has identified close precedents for each component:

- **Observer motion and localization uncertainty:** action/actuator-model learning and localization (Stone et al.); odometry-based joint multi-robot localization (Wan et al.).
- **Intent or policy inference:** Bayesian goal inference (Jain and Argall); Bayesian inference over human action-model rationality (Fisac et al.); AHT teammate modelling (PLASTIC, ATPO, CITS).
- **Joint localization and another latent inference variable:** semantic SLAM jointly estimates poses and object-class probabilities (Tchuiev and Indelman).
- **Execution-error inference:** GEM estimates execution errors of an observed actor.

The most distinctive aspect of the current testbed is therefore not any one of these ingredients. It is the explicit finite joint filtering experiment in which the observer's own commanded-versus-executed motion uncertainty is estimated alongside its position and a position-reactive teammate type, and the consequences for teammate inference and coordination are measured.

Even this narrower description should remain a **candidate contribution**, not a novelty or priority claim, until the full texts and forward citations of the closest works have been checked more systematically. A particularly important unresolved search target is work that combines a belief over the observer's pose with an action likelihood for another agent while also learning the observer's own transition or actuation model.


---

## Closest formulation-level comparator: Human-Robot Mutual Adaptation

A particularly important paper emerged from the focused search:

**Nikolaidis, Zhu, Hsu, and Srinivasa, "Human-Robot Mutual Adaptation in Shared Autonomy" (HRI 2017).**  
[Author-hosted full text](https://www.stefanosnikolaidis.net/papers/hri2017b.pdf) · [CMU publication record](https://publications.ri.cmu.edu/human-robot-mutual-adaptation-in-shared-autonomy) · [arXiv:1701.07851](https://arxiv.org/abs/1701.07851)

This is a closer formulation-level comparator than a generic intent-recognition paper. It models a human teammate's latent mode and adaptability in a mixed-observability Markov decision process (MOMDP).

### What the paper estimates

The robot maintains a joint belief over two partially observable human variables:
- (m_h): the human's current modal policy;
- (alpha): the human's adaptability, which affects the probability of switching modes.

The paper gives a Bayesian mode update of the form:

\[
b'(m'_h)=\eta\,O(m'_h,x'_r,a_h)
\sum_{m_h}T_{m_h}(x_r,\alpha,m_h,a_r,m'_h)b(m_h),
\]

and a MOMDP belief update over both latent variables:

\[
b'(\alpha',m'_h)=\eta\,O(m'_h,x'_r,a_h)
\sum_{\alpha,m_h}
T_\alpha(\alpha,a_r,\alpha')
T_{m_h}(x_r,\alpha,m_h,a_r,m'_h)
b(\alpha,m_h).
\]

Here the human action is evidence about the human mode, and the robot's action can influence the human's future mode through the adaptation model.

### Why this is close to our project

There are three substantial overlaps:

1. It explicitly maintains a **joint Bayesian belief over a teammate's behavioural mode and an additional latent parameter**.
2. The teammate action likelihood is conditioned on the robot configuration, so the physical state is part of the behavioural inference model.
3. It studies how uncertainty about a teammate's behaviour affects coordination and task performance.

This is a much stronger precedent than simply saying that Bayesian intent inference exists. In particular, it means we should not claim that joint inference over teammate policy and a latent teammate-related parameter, or conditioning a teammate action likelihood on robot state, is novel.

### The key modelling distinction

In the paper's MOMDP formulation, the robot configuration (x_r) is part of the observable state. The authors state that it transitions deterministically under the robot's actions, and define (T_x) as a deterministic mapping. The partially observable variables are the human adaptability and human mode.

Our filter instead maintains uncertainty over the observing robot's own position and execution-noise hypothesis, in addition to teammate type:

\[
b_t(x,\theta,\nu).
\]

The distinction is not simply that one paper is Bayesian and the other is not. Both are Bayesian. It is that the uncertainty in our formulation includes the observer's own action-execution pathway, which affects the distribution over its subsequent position and therefore the position-conditioned likelihood of the teammate's behaviour.

The 2017 paper's stated MOMDP formulation does not include an unknown observer-side command-to-execution parameter jointly inferred with robot position and teammate mode. Its robot configuration is treated as observable and deterministic in the MOMDP state transition. This is a difference in the formulation inspected, not proof that the broader MOMDP framework could not be extended.

### Comparison with our filter

| Modelling element | Nikolaidis et al. (2017) | Current project |
|---|---|---|
| Teammate behavioural variable | Human modal policy (m_h) | Teammate type \(\theta\) |
| Additional latent parameter | Human adaptability \(\alpha\) | Observer execution noise \(\nu\) |
| Robot configuration | Observable state | Latent position belief \(x\) |
| Robot action transition | Deterministic in the MOMDP formulation | Stochastic command-to-execution and position transition |
| Teammate action likelihood conditioned on robot state | Yes | Yes, integrated over the position belief |
| Joint inference | \(b(\alpha,m_h)\) | \(b(x,\theta,\nu)\) |
| Main application | Human-robot shared autonomy and mutual adaptation | Ad hoc teamwork with position-reactive simulated teammates |

### Implication for the research contribution

This paper materially narrows the contribution we can plausibly claim. A defensible distinction is not "joint Bayesian teammate inference" or "state-conditioned teammate modelling". Those ideas are already present.

The candidate contribution is more specific:

> An empirical investigation of how explicitly representing and estimating the observing robot's own stochastic motion-execution uncertainty, while maintaining a belief over its position and a position-reactive teammate type, affects teammate inference and coordination.

Even this wording remains provisional until the broader literature search is completed. The 2017 MOMDP is a conceptual/formulation comparator; it is not a direct baseline that has been implemented or experimentally compared in this repository.

### Important follow-up

The paper's formulation suggests a useful comparison question for the final report: could our model be described as a MOMDP whose partially observable state is expanded to include robot position and observer execution noise, in addition to teammate type? At a high level, yes, a MOMDP/POMDP formalism can represent such latent state. Therefore, the contribution should be described as the particular model factorization, observation/transition assumptions, finite filter, and empirical evaluation—not as a new class of probabilistic model.

A future comparison should inspect whether the same expansion has already been used in robotics or AHT work, particularly under uncertain robot odometry or actuation.

---

## Focused check: 2026 Bayesian multi-robot intention prediction and pose uncertainty

**Verhees et al., "Predicting and Sharing of Multi-Human Intentions in Multi-Robot Systems: A Bayesian Approach" (International Journal of Social Robotics, published 4 March 2026).**
[Publisher full text](https://doi.org/10.1007/s12369-026-01382-2)

This is an important recent adjacent paper and should be included in future versions of the literature review. It proposes Bayesian prediction of human navigational intent in a multi-human, multi-robot setting, with robots sharing predicted intentions. The method computes human pose from RGB-D camera data, tracks people with Kalman-filter prediction/update and data association, and estimates goal hypotheses from position and orientation likelihoods.

**Why it is close.** The paper explicitly recognizes that moving from its fixed-camera experiments to mobile robots introduces robot-position and perception errors. It states that residual pose uncertainty may propagate through perception and intention prediction, potentially affecting prediction accuracy, and identifies systematic evaluation of that effect as an open challenge. It suggests SLAM as a way to represent targets and people in a shared map.

**Crucial distinction.** In the reported experiments, cameras are fixed and robot poses are known and static. The paper therefore does not evaluate an observer robot with uncertain self-position caused by stochastic command-to-execution dynamics. Nor does its stated method jointly estimate a latent parameter for the observing robot's own execution reliability with a teammate policy/type. Its latent hypotheses concern the observed humans' navigational goals; its pose tracking concerns the humans, not an online posterior over the observer robot's own actuation-noise parameter.

**Implication for our positioning.** This paper is a particularly relevant precedent for the pathway "pose uncertainty can propagate into Bayesian intention prediction." It makes that interaction an explicit known concern, rather than an unexplored conceptual possibility. It does not, based on the formulation and experiments inspected, resolve the more specific observer-side self-motion problem in this repository. We should therefore describe our project as a controlled investigation of one such coupling, not as the first work to connect localization uncertainty and intent inference.

### Updated formulation-level conclusion

The focused search has now established these distinctions:

- Nikolaidis et al. (2017) jointly infer teammate mode and adaptability, with robot configuration treated as observable in the MOMDP formulation.
- Verhees et al. (2026) perform Bayesian intention prediction in multi-robot settings and explicitly identify residual robot-pose uncertainty propagating into intent prediction as an open evaluation issue; their experiments use fixed cameras and known static robot poses.
- Localization and SLAM work already treats uncertain robot motion and pose estimation.
- POMDP/I-POMDP frameworks can represent stochastic transitions, partial observations, and latent models of other agents.
- The present project explicitly represents a discrete observer-side execution-noise hypothesis together with observer position and teammate type, then evaluates the consequences in a controlled grid-world.

The defensible contribution statement remains:

> This project empirically studies how explicitly representing the observing robot's own motion-execution uncertainty, jointly with its position and a position-reactive teammate type, affects teammate inference and coordination in a controlled ad hoc teamwork environment.

This is a description of the implemented research question and scope, not a priority claim. The literature review remains targeted rather than systematic; a definitive novelty assessment would require documented database searches, citation chaining, and full-text checks of additional work on joint localization and agent-intent inference.

### Review note for the final report

When citing Verhees et al. (2026), state both sides of the comparison: the authors explicitly flag pose uncertainty as a challenge for intention prediction, but their experiments assume fixed cameras and known static robot poses. Do not imply that they already estimate mobile-robot self-localization uncertainty, and do not imply that their open-challenge statement proves our approach is novel.
