# Architecture and inference flow

This document describes how the simulator, Bayesian filters, agents, and experiment scripts fit together. It is a guide to the current implementation, not a specification of a more general robotics system.

## 1. System overview

The project separates the simulated world from the observing agent's inference. The environment samples the robot's actual motion and generates observations. The agent receives the commanded action and available observations, updates its belief, and selects its next action.

```mermaid
flowchart LR
    subgraph World["Simulated environment"]
        W["Grid world and item state"]
        N["Execution-noise model"]
        P["Partial / noisy observations"]
        T["Teammate policy"]
        W --> N
        N --> P
        W --> T
    end

    subgraph Agent["Observing robot"]
        B["Belief update"]
        A["Agent / planner"]
        B --> A
    end

    P --> B
    T --> B
    A -->|"commanded action"| N
    A -->|"position / task decisions"| W
```

The separation matters: the commanded action is an input to the execution model, not a guarantee about the action that occurred.

## 2. Joint belief update

The position-aware filter represents uncertainty over:

- `$x_t# Architecture and inference flow

This document describes how the simulator, Bayesian filters, agents, and experiment scripts fit together. It is a guide to the current implementation, not a specification of a more general robotics system.

## 1. System overview

The project separates the simulated world from the observing agent's inference. The environment samples the robot's actual motion and generates observations. The agent receives the commanded action and available observations, updates its belief, and selects its next action.

```mermaid
flowchart LR
    subgraph World["Simulated environment"]
        W["Grid world and item state"]
        N["Execution-noise model"]
        P["Partial / noisy observations"]
        T["Teammate policy"]
        W --> N
        N --> P
        W --> T
    end

    subgraph Agent["Observing robot"]
        B["Belief update"]
        A["Agent / planner"]
        B --> A
    end

    P --> B
    T --> B
    A -->|"commanded action"| N
    A -->|"position / task decisions"| W
```

The separation matters: the commanded action is an input to the execution model, not a guarantee about the action that occurred.

## 2. Joint belief update

The position-aware filter represents uncertainty over:

: the observing robot's true grid position;
- `$\\theta# Architecture and inference flow

This document describes how the simulator, Bayesian filters, agents, and experiment scripts fit together. It is a guide to the current implementation, not a specification of a more general robotics system.

## 1. System overview

The project separates the simulated world from the observing agent's inference. The environment samples the robot's actual motion and generates observations. The agent receives the commanded action and available observations, updates its belief, and selects its next action.

```mermaid
flowchart LR
    subgraph World["Simulated environment"]
        W["Grid world and item state"]
        N["Execution-noise model"]
        P["Partial / noisy observations"]
        T["Teammate policy"]
        W --> N
        N --> P
        W --> T
    end

    subgraph Agent["Observing robot"]
        B["Belief update"]
        A["Agent / planner"]
        B --> A
    end

    P --> B
    T --> B
    A -->|"commanded action"| N
    A -->|"position / task decisions"| W
```

The separation matters: the commanded action is an input to the execution model, not a guarantee about the action that occurred.

## 2. Joint belief update

The position-aware filter represents uncertainty over:

- `$x_t# Architecture and inference flow

This document describes how the simulator, Bayesian filters, agents, and experiment scripts fit together. It is a guide to the current implementation, not a specification of a more general robotics system.

## 1. System overview

The project separates the simulated world from the observing agent's inference. The environment samples the robot's actual motion and generates observations. The agent receives the commanded action and available observations, updates its belief, and selects its next action.

```mermaid
flowchart LR
    subgraph World["Simulated environment"]
        W["Grid world and item state"]
        N["Execution-noise model"]
        P["Partial / noisy observations"]
        T["Teammate policy"]
        W --> N
        N --> P
        W --> T
    end

    subgraph Agent["Observing robot"]
        B["Belief update"]
        A["Agent / planner"]
        B --> A
    end

    P --> B
    T --> B
    A -->|"commanded action"| N
    A -->|"position / task decisions"| W
```

The separation matters: the commanded action is an input to the execution model, not a guarantee about the action that occurred.

## 2. Joint belief update

The position-aware filter represents uncertainty over:

: the observing robot's true grid position;
: the teammate's behavioural type;
- (
u): the observing robot's execution-noise parameter.

Its belief is `$b_t(x, \\theta, \\nu)# Architecture and inference flow

This document describes how the simulator, Bayesian filters, agents, and experiment scripts fit together. It is a guide to the current implementation, not a specification of a more general robotics system.

## 1. System overview

The project separates the simulated world from the observing agent's inference. The environment samples the robot's actual motion and generates observations. The agent receives the commanded action and available observations, updates its belief, and selects its next action.

```mermaid
flowchart LR
    subgraph World["Simulated environment"]
        W["Grid world and item state"]
        N["Execution-noise model"]
        P["Partial / noisy observations"]
        T["Teammate policy"]
        W --> N
        N --> P
        W --> T
    end

    subgraph Agent["Observing robot"]
        B["Belief update"]
        A["Agent / planner"]
        B --> A
    end

    P --> B
    T --> B
    A -->|"commanded action"| N
    A -->|"position / task decisions"| W
```

The separation matters: the commanded action is an input to the execution model, not a guarantee about the action that occurred.

## 2. Joint belief update

The position-aware filter represents uncertainty over:

- `$x_t# Architecture and inference flow

This document describes how the simulator, Bayesian filters, agents, and experiment scripts fit together. It is a guide to the current implementation, not a specification of a more general robotics system.

## 1. System overview

The project separates the simulated world from the observing agent's inference. The environment samples the robot's actual motion and generates observations. The agent receives the commanded action and available observations, updates its belief, and selects its next action.

```mermaid
flowchart LR
    subgraph World["Simulated environment"]
        W["Grid world and item state"]
        N["Execution-noise model"]
        P["Partial / noisy observations"]
        T["Teammate policy"]
        W --> N
        N --> P
        W --> T
    end

    subgraph Agent["Observing robot"]
        B["Belief update"]
        A["Agent / planner"]
        B --> A
    end

    P --> B
    T --> B
    A -->|"commanded action"| N
    A -->|"position / task decisions"| W
```

The separation matters: the commanded action is an input to the execution model, not a guarantee about the action that occurred.

## 2. Joint belief update

The position-aware filter represents uncertainty over:

: the observing robot's true grid position;
- `$\\theta# Architecture and inference flow

This document describes how the simulator, Bayesian filters, agents, and experiment scripts fit together. It is a guide to the current implementation, not a specification of a more general robotics system.

## 1. System overview

The project separates the simulated world from the observing agent's inference. The environment samples the robot's actual motion and generates observations. The agent receives the commanded action and available observations, updates its belief, and selects its next action.

```mermaid
flowchart LR
    subgraph World["Simulated environment"]
        W["Grid world and item state"]
        N["Execution-noise model"]
        P["Partial / noisy observations"]
        T["Teammate policy"]
        W --> N
        N --> P
        W --> T
    end

    subgraph Agent["Observing robot"]
        B["Belief update"]
        A["Agent / planner"]
        B --> A
    end

    P --> B
    T --> B
    A -->|"commanded action"| N
    A -->|"position / task decisions"| W
```

The separation matters: the commanded action is an input to the execution model, not a guarantee about the action that occurred.

## 2. Joint belief update

The position-aware filter represents uncertainty over:

- `$x_t# Architecture and inference flow

This document describes how the simulator, Bayesian filters, agents, and experiment scripts fit together. It is a guide to the current implementation, not a specification of a more general robotics system.

## 1. System overview

The project separates the simulated world from the observing agent's inference. The environment samples the robot's actual motion and generates observations. The agent receives the commanded action and available observations, updates its belief, and selects its next action.

```mermaid
flowchart LR
    subgraph World["Simulated environment"]
        W["Grid world and item state"]
        N["Execution-noise model"]
        P["Partial / noisy observations"]
        T["Teammate policy"]
        W --> N
        N --> P
        W --> T
    end

    subgraph Agent["Observing robot"]
        B["Belief update"]
        A["Agent / planner"]
        B --> A
    end

    P --> B
    T --> B
    A -->|"commanded action"| N
    A -->|"position / task decisions"| W
```

The separation matters: the commanded action is an input to the execution model, not a guarantee about the action that occurred.

## 2. Joint belief update

The position-aware filter represents uncertainty over:

: the observing robot's true grid position;
: the teammate's behavioural type;
- (
u): the observing robot's execution-noise parameter.

. The update marginalizes over the unobserved executed action and previous robot position, combining:

1. the previous joint belief;
2. the teammate-movement likelihood under each hypothesized position and type;
3. the probability of each executed action given the command and hypothesized execution noise;
4. the self-perception likelihood for the observed executed action;
5. the robot's position transition.

```mermaid
flowchart TD
    B0["Prior belief bₜ(x, θ, ν)"]
    U["Command uₜ"]
    V["Candidate execution noise ν"]
    A["Marginalize executed action aₜ"]
    O["Self-observation likelihood P(oₜ | aₜ, ρ)"]
    X["Position transition P(xₜ₊₁ | xₜ, aₜ)"]
    M["Teammate likelihood P(yₜ₊₁ᵐᵃᵗᵉ | xₜ, θ, hₜ)"]
    Z["Combine factors and normalize"]
    B1["Posterior bₜ₊₁(x, θ, ν)"]

    B0 --> Z
    U --> A
    V --> A
    A --> O
    A --> X
    O --> Z
    X --> Z
    M --> Z
    Z --> B1
```

The diagram is conceptual: the implementation enumerates the finite candidate states and actions rather than invoking separate learned modules for each factor.

### Environment-specific item-pickup evidence

The position-aware filter can additionally apply an item-pickup observation constraint. In this simulator, an item's disappearance can constrain where the observing robot must have been, given the teammate's observed position. This is an extra localization cue supplied by the grid-world task; it is not a generic property of Bayesian filtering.

The no-item-fix agent disables this constraint, allowing its effect to be studied separately. The exact mathematical expression and implementation mapping are documented in [mathematical_formulation.md](mathematical_formulation.md).

## 3. Code map

| Component | Main files | Responsibility |
|---|---|---|
| Environment | `ahtnoise/env/gridworld.py` | Grid, robot and item state, transitions |
| Execution noise | `ahtnoise/env/noise.py` | Stochastic command-to-execution model |
| Partial observations | `ahtnoise/env/partial.py` | Noisy / partial observation support |
| Teammate policies | `ahtnoise/teammates/library.py` | Hand-coded teammate behaviour types |
| Type-only inference | `ahtnoise/inference/belief.py` | Belief over teammate type without joint position tracking |
| Position-aware inference | `ahtnoise/inference/pos_belief.py` | Joint belief over position, teammate type, and execution noise |
| Agent variants | `ahtnoise/agents/agents.py` | Planners and comparison baselines |
| Episode runner | `ahtnoise/runner.py` | Connects environment, agents, and episode outcomes |
| Main experiments | `experiments/run_main.py` | Runs the principal comparison datasets |
| Robustness experiments | `experiments/step4_robustness.py` | Runs sensitivity and model-misspecification designs |
| Analysis | `experiments/analyze_step4.py`, `analyze_step5.py`, `analyze_robustness.py` | Validates episode identity and summarizes results |
| Tests | `tests/` | Unit, boundary, inference, and experiment-analysis checks |

## 4. Compared agent variants

The experiment suite compares agents with different information and inference assumptions. The names used in result files include:

- **oracle**: reference agent with privileged access to the true teammate type / relevant state information;
- **joint**: position-aware joint Bayesian filter with item-pickup localization evidence;
- **joint_nomask**: joint filter without the item-pickup localization constraint;
- **fixed_noise**: position-aware filter with execution noise fixed rather than inferred;
- **percep_trust**: dead-reckoning baseline that uses perceived executed motion;
- **type_only**: teammate-type inference without the joint position/noise belief.

These are experimental baselines, not interchangeable implementations of the same information set. Consult the findings documents for the exact comparisons and qualifications in each experiment.

## 5. Where to go next

- [Mathematical formulation](mathematical_formulation.md) — full factorization and update.
- [Step 3 findings](findings_step3.md) — initial experiments and development.
- [Step 4 findings](findings_step4.md) — main comparison and robustness results.
- [Step 5 findings](findings_step5.md) — time-resolved belief analysis.
- [Claims and limitations](claims_and_limitations.md) — evidence boundaries.
- [Reproducibility](reproducibility.md) — environment, tests, and experiment commands.
