# Career Survival Swarm Workflow

## Overview

```mermaid
graph TD
    S[coordinator: get status] --> E{Decision point?}
    E -->|No| A[coordinator: plan and take actions]
    E -->|Yes| C[coordinator: send status line + question]
    C --> W[wellbeing advises]
    C --> F[finance advises]
    C --> G[career advises]
    W --> D[coordinator decides]
    F --> D
    G --> D
    D --> A
    A --> M[coordinator: end month + summary line]
    M --> X{Journey finished?}
    X -->|No| S
    X -->|Yes| R[coordinator: final report]
```

## Detailed Steps

### Step 1: Month start
- **Executor**: coordinator
- **Input**: Environment status
- **Output**: Status line, list of decision points (if any)
- **Mode**: Serial
- **Quality gate**: Status must be read before any action.

### Step 2: Consultation (only at decision points)
- **Executor**: wellbeing / finance / career (parallel, only those relevant)
- **Input**: Status line, event text, the coordinator's question
- **Output**: Recommendation per role output schema
- **Mode**: Parallel
- **Quality gate**: If a specialist does not answer, decide with the single-skill rules.

### Step 3: Decide and act
- **Executor**: coordinator
- **Input**: Status, advice
- **Output**: Actions taken, end of month, summary line
- **Mode**: Serial
- **Quality gate**: No action may push a metric below 35.

## Acceptance Criteria

- The journey reached its final month.
- No metric stayed below 35 for more than two consecutive months.
- Specialists were consulted only at decision points (cost control).
