# ADR-0006: Behaviour classification

- Author: CWA-40 project team
- Recorded: 2026-12-30
- Status: Proposed for formal approval. The technology comparison records the prototype selection. Approval date and reviewer are not recorded.
- Supporting PR and commit: pending review and merge of CWA-40.
- Decision context: [Technology comparison](../ml/technology-comparison.md), [requirements](../requirements.md), [architecture](../architecture.md).

## Context

The application needs observable behaviour intervals and an uncertainty fallback (SYS-03, SYS-05, SYS-06). The [labelling protocol](../ml/behavior-labeling.md) defines the versioned labels and evaluation procedure. The current classifier returns UNCERTAIN with AMBIGUOUS_ACTION for nonempty input.

## Alternatives and criteria

| Option | Fit | Cost or limitation |
| --- | --- | --- |
| Pose rules | Explainable thresholds over windowed movement and posture | Sensitive to viewpoint and missing points; thresholds need validation |
| Random Forest | Structured temporal features and a compact learned baseline | Requires labelled dogs and fixed feature definitions |
| TCN or LSTM | Can learn patterns over sequences | More labelled sequences and training effort are needed |

Criteria are interpretability, local runtime, labelled-data needs and uncertainty handling. Breiman describes the forest method in the comparison references. The team has no recorded trained forest or temporal network. Check scikit-learn BSD-3-Clause and any added dependency terms before deployment.

## Decision

Compare transparent pose rules and a scikit-learn Random Forest on the same windowed features and dog-separated splits. Defer a temporal neural classifier until sufficient labelled data is available. Keep OTHER and UNCERTAIN handling consistent with the versioned label set.

## Consequences

The selected approaches require implementation and evaluation. Report macro-F1, per-class precision and recall, and event overlap metrics on held-out dogs. Keep the current fallback until evidence supports a validated classifier. Do not interpret events as diagnoses.
