# Literature gap table (searched Dec 2026; ~12 queries -- NOT exhaustive. Verify on Google Scholar/arXiv.)

| Work | What it models | Whose error / noise? | Relation to this project |
|---|---|---|---|
| Mirsky et al., "A Survey of Ad Hoc Teamwork Research" (arXiv 2202.10450) | Whole AHT field, open problems | n/a | Read first; locate your subtask (teammate identification) |
| PLASTIC family (Barrett, Stone et al.) | Bayesian belief over teammate types + best response | teammate types; no own-execution error found | Baseline paradigm (type-only inference) |
| Ribeiro et al., "Assisting Unknown Teammates in Unknown Tasks" (arXiv 2201.03538) and ATPO "Making Friends in the Dark" (arXiv 2310.01439) | AHT under partial observability; belief over task + teammate model | environment partial observability; teammate actions may be unobserved | Closest AHT work; check whether own actuation noise is modelled |
| Yourdshahi, Alves et al., OEATE (JAAMAS 36:45, 2022) | Online teammate type AND parameter estimation, decentralised task execution | teammate parameters | Similar estimation goal, different noise source |
| Jin et al., "Decentralized Inference via Capability Type Structures" (arXiv 2304.13957) | AHT with differing capabilities; extension to noisy observations | observation noise | Noisy-observation precedent |
| HOTSPOT (human-robot AHT platform) | AHT with robot perceptual limitations | robot perception | Closest HRI precedent (found in an earlier search) |
| Gmytrasiewicz & Doshi, I-POMDP (JAIR 2005) | Beliefs over physical state AND models of other agents | general | FORMAL FRAMEWORK: our filter is a special case (finite subintentional types). Method novelty is NOT claimable |
| Alanqary et al., BToM with action mistakes (ICRA 2021 workshop); Zhi-Xuan et al. 2020 | Goal inference for agents that make execution mistakes | the OBSERVED agent's errors | Contrast: we model the OBSERVER's own errors |
| GEM, "Generative Error Model" (arXiv 2103.15171) | Infers representational errors of an actor | the actor | Same contrast |
| Dimova-Edeleva et al., Sci. Rep. 2022 | Human brain signals distinguish self- vs agent-related errors | human perception | Motivation only (human side, not robot inference) |
| ERR@HRI 2.0 (arXiv 2507.13468); Stiber et al. | Robot error detection in HRI | robot errors, system vs user view | Motivation / terminology |

## Candidate gap (hedge in any write-up)
In what I retrieved, I found no work that (i) treats the observer-robot's OWN execution/perception
error as a latent variable and (ii) shows how ignoring it corrupts teammate-type inference for
position-reactive teammates. Closest: I-POMDPs (could represent it in principle), noisy-observation
AHT, and BToM models of observed agents' mistakes.
## Still to do
 - Search Stone-group papers 2023-2026, ALA workshop proceedings, "ad hoc teamwork" + "actuation noise" /
   "state estimation" / "localization uncertainty", and I-POMDP applications with noisy actuation.
 - Read the papers themselves; my table rests on abstracts and excerpts.
