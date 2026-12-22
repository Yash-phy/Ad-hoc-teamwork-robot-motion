# Related work and provisional research gap

**Status:** focused preliminary literature map, updated December 2026. This is not a systematic review, and the candidate gap below is deliberately narrow and provisional. The entries summarize the cited papers' stated problem settings and contributions; they should not be read as proof that a topic is absent from the wider literature.

## Scope and terminology

This project studies a specific inference problem in a simulated ad hoc teamwork setting. The observing robot maintains a joint belief over its position, teammate behavioural type, and its **own** motion-execution noise:
`b_t(x, \\theta, \\nu)`.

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
